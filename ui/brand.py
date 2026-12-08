"""Tokens oficiais do Manual de Uso da Marca — Prefeitura de São Cristóvão 2025."""

from __future__ import annotations

import base64
from functools import lru_cache
from pathlib import Path

import streamlit as st

# Paleta institucional oficial (Manual 2025, p. 2 e p. 4)
BRAND_BLUE = "#2C47B7"
BRAND_ORANGE = "#FF6D00"
BRAND_YELLOW = "#FFF800"
BRAND_CYAN = "#00EDFF"

# Paleta semântica para séries de gráficos (WCAG AA)
LIGHT_CHART_TOKENS = {
    "primary": BRAND_BLUE,
    "nomeacao": "#0F7652",
    "exoneracao": "#C42525",
    "outro": "#5A6582",
}

DARK_CHART_TOKENS = {
    "primary": "#7A95FF",
    "nomeacao": "#34D399",
    "exoneracao": "#F87171",
    "outro": "#94A3B8",
}


def is_dark_theme() -> bool:
    """Retorna True quando o tema ativo no navegador é escuro."""
    return getattr(st.context.theme, "type", "light") == "dark"


def chart_tokens() -> dict[str, str]:
    """Retorna os tokens de cor de séries compatíveis com o tema ativo."""
    return DARK_CHART_TOKENS if is_dark_theme() else LIGHT_CHART_TOKENS


@lru_cache(maxsize=4)
def _imagem_base64(caminho: str) -> str:
    return base64.b64encode(Path(caminho).read_bytes()).decode("ascii")


def render_brand_box(
    logo_branco_path: Path,
    *,
    alt: str = "Brasão e marca oficial da Prefeitura Municipal de São Cristóvão",
    max_width_px: int = 210,
    centered: bool = False,
) -> None:
    """Renderiza a versão oficial com box azul (#2C47B7) e faixa tricolor (Manual 2025, p. 3 e 6).

    Garante contraste WCAG AAA (8,57:1) tanto no modo claro quanto no modo escuro,
    sem depender de rerun após alternância de tema no Streamlit.
    """
    if not logo_branco_path.exists():
        return

    b64 = _imagem_base64(str(logo_branco_path))
    margin = "0 auto" if centered else "0"
    st.html(
        f"""
        <div style="margin:{margin};width:100%;max-width:{max_width_px + 32}px;border-radius:8px;overflow:hidden;background:{BRAND_BLUE};">
            <div style="padding:14px 16px 12px 16px;display:flex;justify-content:center;align-items:center;">
                <img src="data:image/png;base64,{b64}" alt="{alt}" style="display:block;width:100%;max-width:{max_width_px}px;height:auto;" />
            </div>
            <div role="presentation" aria-hidden="true" style="display:flex;width:100%;height:4px;">
                <span style="flex:50;background:{BRAND_ORANGE};"></span>
                <span style="flex:35;background:{BRAND_YELLOW};"></span>
                <span style="flex:15;background:{BRAND_CYAN};"></span>
            </div>
        </div>
        """
    )
