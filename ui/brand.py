"""Tokens oficiais do Manual de Uso da Marca — Prefeitura de São Cristóvão 2025."""

from __future__ import annotations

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


def render_brand_stripe(height_px: int = 3) -> None:
    """Renderiza a faixa cromática institucional oficial (50% laranja, 35% amarelo, 15% ciano)."""
    st.html(
        f"""
        <div role="presentation" aria-hidden="true" style="display:flex;width:100%;height:{height_px}px;overflow:hidden;border-radius:2px;">
            <span style="flex:50;background:{BRAND_ORANGE};"></span>
            <span style="flex:35;background:{BRAND_YELLOW};"></span>
            <span style="flex:15;background:{BRAND_CYAN};"></span>
        </div>
        """
    )
