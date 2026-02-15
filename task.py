import pandas as pd
from pandas.errors import UndefinedVariableError
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    
    colRe = re.compile(r"[a-zA-Z_]+$")
    roleRe = re.compile(r"[\\&|@;:{}\[\]!<>=?%$]")
    
    if roleRe.search(role):
        return pd.DataFrame()
    if not (all(colRe.fullmatch(str(col)) for col in df.columns) and colRe.fullmatch(new_column)):
        return pd.DataFrame()
    
    df2 = df.copy()
    try:
        df2[new_column] = df2.eval(role)
    except (UndefinedVariableError, SyntaxError, TypeError):
        return pd.DataFrame()
    return df2