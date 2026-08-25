"""
verify_form.py — Verificación determinística de formularios ODK XLSForm
Uso: python3 verify_form.py <ruta_al_formulario.xlsx>
"""

import sys
import pandas as pd


def verify(path: str) -> bool:
    errors = []
    warnings = []

    # 1. Verificar hojas
    try:
        xl = pd.ExcelFile(path)
        required_sheets = {"survey", "choices", "settings"}
        missing = required_sheets - set(xl.sheet_names)
        if missing:
            errors.append(f"Faltan hojas: {missing}")
            print("\n".join(f"❌ {e}" for e in errors))
            return False
    except Exception as e:
        print(f"❌ No se pudo abrir el archivo: {e}")
        return False

    df = pd.read_excel(path, sheet_name="survey")
    df_c = pd.read_excel(path, sheet_name="choices")
    df_set = pd.read_excel(path, sheet_name="settings")

    # 2. Balance de grupos y repeats
    begins = df["type"].str.startswith("begin_group", na=False).sum()
    begins_r = df["type"].str.startswith("begin_repeat", na=False).sum()
    ends = (df["type"] == "end_group").sum()
    ends_r = (df["type"] == "end_repeat").sum()
    if begins != ends:
        errors.append(f"Grupos desbalanceados: {begins} begin_group vs {ends} end_group")
    else:
        print(f"✅ Grupos: {begins} begin_group / {ends} end_group")
    if begins_r != ends_r:
        errors.append(f"Repeats desbalanceados: {begins_r} begin_repeat vs {ends_r} end_repeat")
    else:
        print(f"✅ Repeats: {begins_r} / {ends_r}")

    # 3. Ningún begin_group sin relevant
    mask_bg = df["type"].str.startswith("begin_group", na=False)
    sin_rel = df[mask_bg & df["relevant"].isna()]["name"].tolist()
    if sin_rel:
        errors.append(f"begin_group sin relevant: {sin_rel}")
    else:
        print("✅ Todos los begin_group tienen relevant")

    # 4. Relevant rotos
    bad_rel = df[df["relevant"].str.contains(r"or or|and and", na=False, regex=True)]
    if len(bad_rel) > 0:
        errors.append(f"Relevant rotos: {bad_rel['name'].tolist()}")
    else:
        print("✅ Relevant sintaxis OK")

    # 5. Constraints
    xpath_pattern = r"regex|>=|<=|>|<|=|and|or|not\(|string-length|count-selected|selected\("
    bad_c_rows = df[
        df["constraint"].notna()
        & ~df["constraint"].str.contains(xpath_pattern, na=False, regex=True)
    ]
    if len(bad_c_rows) > 0:
        warnings.append(f"Constraints sospechosos: {bad_c_rows['name'].tolist()}")
    else:
        print("✅ Constraints OK")

    # 6. Settings
    if "default_language" in df_set.columns:
        lang = df_set["default_language"].iloc[0]
        if str(lang) not in ("Español", "Spanish (es)"):
            warnings.append(f"default_language = '{lang}' (esperado: Español)")
        else:
            print(f"✅ default_language = {lang}")
    if "style" in df_set.columns:
        style_val = df_set["style"].iloc[0]
        if pd.notna(style_val) and str(style_val).strip():
            warnings.append(f"style = '{style_val}' (debe estar vacío)")
        else:
            print("✅ style vacío OK")

    # 7. constraint_message vacío cuando hay constraint
    msg_col = next((c for c in df.columns if "constraint_message" in c), None)
    if msg_col:
        has_constraint = df["constraint"].notna()
        missing_msg = df[has_constraint & df[msg_col].isna()]["name"].tolist()
        if missing_msg:
            warnings.append(f"constraint sin constraint_message: {missing_msg}")
        else:
            print("✅ constraint_messages OK")
    else:
        warnings.append("Columna constraint_message no encontrada")

    # 8. Detección automática Módulo B (Dirección en cascada)
    modulo_b_activo = False
    cascada_fields = {"ciudad_reside", "territorio_reside", "etapa_reside", "lotep_reside"}
    survey_names = set(df["name"].dropna().tolist())
    if cascada_fields.issubset(survey_names):
        modulo_b_activo = True
        print("\n🏘️  Módulo B (Dirección en cascada) detectado — verificando...")

        # 8a. Columnas de choices
        choices_cols = set(df_c.columns.tolist())
        required_choice_cols = {
            "list_name", "name", "label",
            "filter_ciudad", "filter_territorio", "filter_etapa", "filter_manzana"
        }
        missing_cols = required_choice_cols - choices_cols
        if missing_cols:
            errors.append(f"Módulo B: faltan columnas en choices: {missing_cols}")
        else:
            print("✅ Módulo B: columnas de choices correctas")

        # 8b. Listas mínimas
        required_lists = {"ciudad", "territorio", "etapa", "lotep"}
        existing_lists = set(df_c["list_name"].dropna().unique())
        missing_lists = required_lists - existing_lists
        if missing_lists:
            errors.append(f"Módulo B: faltan listas: {missing_lists}")
        else:
            lote_count = len(df_c[df_c["list_name"] == "lotep"])
            print(f"✅ Módulo B: listas presentes (lotep: {lote_count} filas)")

        # 8c. dir_ok
        if "dir_ok" not in survey_names:
            warnings.append("Módulo B: falta calculate 'dir_ok'")
        else:
            print("✅ Módulo B: dir_ok presente")

        # 8d. choice_filter en cascada
        cascade_fields = ["territorio_reside", "etapa_reside", "manzana_reside",
                          "terraza_reside", "torre_reside", "lotep_reside"]
        sin_cf = []
        for field in cascade_fields:
            row = df[df["name"] == field]
            if not row.empty and "choice_filter" in df.columns:
                cf = row["choice_filter"].iloc[0]
                if pd.isna(cf) or not str(cf).strip():
                    sin_cf.append(field)
        if sin_cf:
            warnings.append(f"Módulo B: campos sin choice_filter: {sin_cf}")
        else:
            print("✅ Módulo B: choice_filter verificados")

    # Resumen
    print(f"\n📋 Filas survey: {len(df)} | Filas choices: {len(df_c)}")
    if modulo_b_activo:
        print("📋 Módulo B (Dirección en cascada): ACTIVO")

    if errors:
        print("\n❌ ERRORES (bloquean el formulario):")
        for e in errors:
            print(f"  ❌ {e}")
    if warnings:
        print("\n⚠️  ADVERTENCIAS (revisar):")
        for w in warnings:
            print(f"  ⚠️  {w}")

    if not errors and not warnings:
        print("\n✅ Formulario verificado sin errores ni advertencias")
    elif not errors:
        print("\n✅ Sin errores críticos (revisar advertencias)")

    return len(errors) == 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 verify_form.py <ruta_formulario.xlsx>")
        sys.exit(1)
    ok = verify(sys.argv[1])
    sys.exit(0 if ok else 1)
