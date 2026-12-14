from pathlib import Path
import pandas as pd
import duckdb
import streamlit as st

st.title("Hello world:  This is my first streamlit app")

st.set_page_config(page_title="My app", page_icon="🎨", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}
h1 {
    color: #155eef !important;
}
.stButton > button {
    background-color: #155eef;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title(": Mister Thanakorn Phongphet ID 683020572-7")

ROOT_DIR = Path(__file__).resolve().parent
DB_PATH = ROOT_DIR / "northwind.duckdb"
LAYERS = ("raw", "staging", "warehouse")


def run_query(sql: str, parameters: tuple = ()):
    connection = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return connection.execute(sql, parameters).fetchdf()
    finally:
        connection.close()


def quote_identifier(identifier: str) -> str:
    return '"' + identifier.replace('"', '""') + '"'


def layer_for_schema(schema: str) -> str | None:
    if schema == "raw":
        return "raw"
    if schema == "staging" or schema.endswith("_staging"):
        return "staging"
    if schema == "warehouse" or schema.endswith("_warehouse"):
        return "warehouse"
    return None


st.set_page_config(page_title="คลังข้อมูล Northwind", page_icon="📊", layout="wide")
st.title("คลังข้อมูล Northwind")

st.markdown(
    """
    <style>
    @media print {
        @page {
            size: landscape;
            margin: 10mm;
        }

        header,
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        footer,
        section[data-testid="stSidebar"] {
            display: none !important;
        }

        html,
        body,
        [data-testid="stAppViewContainer"],
        [data-testid="stMain"],
        [data-testid="stMainBlockContainer"] {
            height: auto !important;
            max-height: none !important;
            overflow: visible !important;
            position: static !important;
        }

    }
    </style>
    """,
    unsafe_allow_html=True,
)

if not DB_PATH.is_file():
    st.error(f"ไม่พบฐานข้อมูล: {DB_PATH}")
    st.stop()

tables = run_query(
    """
    SELECT table_schema, table_name
    FROM information_schema.tables
    ORDER BY table_schema, table_name
    """
)
tables["layer"] = tables["table_schema"].map(layer_for_schema)
tables = tables.dropna(subset=["layer"])
columns = run_query(
    """
    SELECT table_schema, table_name, column_name
    FROM information_schema.columns
    ORDER BY table_schema, table_name, ordinal_position
    """
)
columns["layer"] = columns["table_schema"].map(layer_for_schema)
columns = columns.dropna(subset=["layer"])

if tables.empty:
    st.warning("ยังไม่พบตารางในชั้น raw, staging หรือ warehouse")
    st.stop()

layer_counts = tables["layer"].value_counts().reindex(LAYERS, fill_value=0)
counts_summary = " · ".join(f"{layer} {layer_counts[layer]}" for layer in LAYERS)
st.markdown(f"## {len(tables)} ตาราง · {counts_summary}")


for layer in LAYERS:
    layer_tables = tables.loc[tables["layer"] == layer]
    st.header(f"{layer} ({len(layer_tables)} ตาราง)")

    for schema, table_name in layer_tables[
        ["table_schema", "table_name"]
    ].itertuples(index=False, name=None):
        column_names = columns.loc[
            (columns["table_schema"] == schema)
            & (columns["table_name"] == table_name),
            "column_name",
        ].tolist()
        table_identifier = (
            f"{quote_identifier(schema)}.{quote_identifier(table_name)}"
        )
        row_count = run_query(
            f"SELECT COUNT(*) AS row_count FROM {table_identifier}"
        ).iloc[0, 0]

        st.subheader(f"{table_name} — {row_count:,} แถว")
        st.caption("คอลัมน์: " + " · ".join(column_names))
