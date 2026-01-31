import pandas as pd

# -----------------------------
# Cargar de Tickers desde CSV para SP500 y FTSE100
# -----------------------------

sp500 = pd.read_csv("sp500.csv")
ftse100 = pd.read_csv("ftse100.csv")

tickers_sp500 = sp500["Symbol"].tolist()
tickers_ftse100 = ftse100["Symbol"].tolist()

# -----------------------------
# Stock ETFs
# -----------------------------

stock_etfs = [
        # Índices Principales y Estilos
        "SPY", "QQQ", "DIA", "IWM", "VTI", "VUG", "VTV", "IWF", "IWD", "IVE",
        # Sectores (SPDR Select Sectors)
        "XLK", "XLF", "XLV", "XLY", "XLP", "XLE", "XLI", "XLB", "XLU", "XLRE",
        # Dividendos y Estratégicos
        "VIG", "VYM", "SCHD", "DVY", "SDY",
        # Internacionales (Con alta antigüedad)
        "EFA", "EEM", "VEU", "EWJ", "VGK"
]

# -----------------------------
# Bond ETFs
# -----------------------------

bond_etfs = [
        # Tesoro de EEUU (Curva de rendimientos)
        "SHY", "IEI", "IEF", "TLT", "BIL", "GOVT", "VGSH", "VGIT", "VGLT",
        # Agregados y Corporativos Grado Inversión
        "AGG", "BND", "LQD", "VCIT", "VCSH", "CORP",
        # Alto Rendimiento (High Yield) y Protegidos (TIPS)
        "HYG", "JNK", "TIP", "VTIP",
        # Municipal y Otros
        "MUB"
    ]

# -----------------------------
# Universo total
# -----------------------------

universo = (
    tickers_sp500 +
    tickers_ftse100 +
    stock_etfs +
    bond_etfs
)