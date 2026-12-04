"""Asistente UNE 157001:2014 — rutas demo y LTI."""

from __future__ import annotations

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from .. import sessions
from ..tools import une_logic as U

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

_SESSIONS: dict[str, dict] = {}


def _key(request: Request, demo: bool) -> str:
    return "demo" if demo else sessions.resolve_session(request)["token"]


def _state(request: Request, demo: bool) -> dict:
    k = _key(request, demo)
    if k not in _SESSIONS:
        _SESSIONS[k] = {"verif": [], "docs": []}
    return _SESSIONS[k]


def _ctx(request: Request, demo: bool) -> dict:
    return {"session_token": "demo" if demo else sessions.resolve_session(request)["token"]}


@router.get("/tools", response_class=HTMLResponse)
def tools_page(request: Request):
    return templates.TemplateResponse(request, "une.html", _ctx(request, False))

@router.get("/demo/une", response_class=HTMLResponse)
def demo_page(request: Request):
    return templates.TemplateResponse(request, "une.html", _ctx(request, True))


@router.get("/demo/datos")
def demo_datos():
    return JSONResponse({"ok": True, **U.datos_completos()})


@router.get("/demo/verificador")
def demo_verificador(request: Request):
    st = _state(request, True)
    return JSONResponse({"checked": st["verif"], "resultado": U.verificar(st["verif"])})


@router.post("/demo/verificador")
async def demo_verificador_guardar(request: Request):
    b = await request.json()
    st = _state(request, True)
    st["verif"] = b.get("checked", [])
    return JSONResponse({"ok": True, "resultado": U.verificar(st["verif"])})


@router.get("/demo/checklist")
def demo_checklist(request: Request):
    st = _state(request, True)
    return JSONResponse({"checked": st["docs"]})


@router.post("/demo/checklist")
async def demo_checklist_guardar(request: Request):
    b = await request.json()
    st = _state(request, True)
    st["docs"] = b.get("checked", [])
    return JSONResponse({"ok": True})


@router.post("/demo/encabezado")
async def demo_encabezado(request: Request):
    b = await request.json()
    return JSONResponse({"texto": U.generar_encabezado(b)})
