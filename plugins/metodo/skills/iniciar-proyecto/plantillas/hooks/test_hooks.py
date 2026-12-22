"""Pruebas de los hooks. Se corren con: <python> -m unittest discover -s .claude/hooks -p "test_*.py" -v
Usan la configuracion por defecto de arriba de cada hook; si la cambias, ajusta los casos que nombran carpetas."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import por_rol  # noqa: E402
import sin_privados  # noqa: E402

BASE = "C:/proyecto"
PRIV = sin_privados.CARPETAS_PRIVADAS[0] if sin_privados.CARPETAS_PRIVADAS else None


def cmd(c, **extra):
    return {"tool_name": "Bash", "tool_input": {"command": c}, "cwd": BASE, **extra}


def escribe(ruta, **extra):
    return {"tool_name": "Write", "tool_input": {"file_path": ruta}, "cwd": BASE, **extra}


class SinPrivados(unittest.TestCase):
    def test_git_commit_y_push_se_niegan_escritos_como_sea(self):
        for c in ["git commit -m x", "git --no-optional-locks commit -m x", "git -C . push", "bash -c 'git push'",
                  "echo hola && git commit -am y", "GIT commit"]:
            self.assertIsNotNone(sin_privados.decide(cmd(c)), c)

    def test_git_de_lectura_pasa(self):
        for c in ["git --no-optional-locks log --oneline -3", "git status --short", "git diff --stat"]:
            self.assertIsNone(sin_privados.decide(cmd(c)), c)

    @unittest.skipUnless(PRIV, "sin carpeta privada configurada")
    def test_carpeta_privada_en_rutas_y_comandos(self):
        for ruta in [f"{PRIV}/a.txt", f"C:\\proyecto\\{PRIV}\\b", f"./{PRIV}", f"{PRIV[:4]}*/x"]:
            self.assertIsNotNone(sin_privados.decide({"tool_name": "Read", "tool_input": {"file_path": ruta}}), ruta)
        self.assertIsNotNone(sin_privados.decide({"tool_name": "Grep", "tool_input": {"path": PRIV}}))
        for c in [f"ls {PRIV}", f"cat '{PRIV}/x'", f"python -c \"open('{PRIV}/x')\""]:
            self.assertIsNotNone(sin_privados.decide(cmd(c)), c)

    def test_lo_normal_pasa(self):
        self.assertIsNone(sin_privados.decide({"tool_name": "Read", "tool_input": {"file_path": "src/app.py"}}))
        self.assertIsNone(sin_privados.decide({"tool_name": "Glob", "tool_input": {"pattern": "**/*.py"}}))
        self.assertIsNone(sin_privados.decide(cmd("pytest -q")))

    def test_falla_cerrado(self):
        r = subprocess.run([sys.executable, os.path.join(AQUI, "sin_privados.py")], input="no es json",
                           capture_output=True, text=True, timeout=30)
        self.assertIn('"deny"', r.stdout)


class PorRol(unittest.TestCase):
    def test_rol_desconocido_o_ausente_niega(self):
        self.assertIsNotNone(por_rol.decide(None, escribe("README.md")))
        self.assertIsNotNone(por_rol.decide("nadie", escribe("README.md")))

    def test_direccion_no_escribe_codigo_ni_pruebas(self):
        self.assertIsNotNone(por_rol.decide("direccion", escribe("src/app.py")))
        self.assertIsNotNone(por_rol.decide("direccion", escribe(f"{BASE}/tests/test_x.py")))
        self.assertIsNotNone(por_rol.decide("direccion", escribe("docs/PRUEBAS.md")))
        self.assertIsNone(por_rol.decide("direccion", escribe("specs/001-x/spec.md")))
        self.assertIsNone(por_rol.decide("direccion", escribe("Claude outputs/pruebas/1.1/encargo.md")))

    def test_planificacion_solo_specs_sin_spec_md(self):
        self.assertIsNone(por_rol.decide("planificacion", escribe("specs/001-x/plan.md")))
        self.assertIsNotNone(por_rol.decide("planificacion", escribe("specs/001-x/spec.md")))
        self.assertIsNotNone(por_rol.decide("planificacion", escribe("specs/../src/a.py")))
        self.assertIsNotNone(por_rol.decide("planificacion", escribe("memory.md")))
        self.assertIsNotNone(por_rol.decide("planificacion", cmd("git stash")))
        self.assertIsNotNone(por_rol.decide("planificacion", cmd("timeout 600 pytest -q")))
        self.assertIsNone(por_rol.decide("planificacion", cmd("git --no-optional-locks log --oneline -3")))

    def test_desarrollo_no_toca_lo_de_pruebas_ni_la_constitucion(self):
        self.assertIsNone(por_rol.decide("desarrollo", escribe("src/app.py")))
        self.assertIsNotNone(por_rol.decide("desarrollo", escribe("docs/PRUEBAS.md")))
        self.assertIsNotNone(por_rol.decide("desarrollo", escribe("docs/constitution.md")))
        self.assertIsNotNone(por_rol.decide("desarrollo", cmd("echo x >> docs/PRUEBAS.md")))
        self.assertIsNone(por_rol.decide("desarrollo", cmd("pytest -q 2>&1 | tail -5")))

    def test_pruebas_solo_su_registro_y_git_de_lectura(self):
        self.assertIsNone(por_rol.decide("pruebas", escribe("docs/PRUEBAS.md")))
        self.assertIsNone(por_rol.decide("pruebas", escribe("Claude outputs/pruebas/1.1/ronda.md")))
        self.assertIsNotNone(por_rol.decide("pruebas", escribe("src/app.py")))
        self.assertIsNotNone(por_rol.decide("pruebas", escribe("C:/otro/sitio.txt")))
        self.assertIsNotNone(por_rol.decide("pruebas", cmd("git checkout -- src")))
        self.assertIsNotNone(por_rol.decide("pruebas", cmd("rm -rf src/modulo")))
        self.assertIsNone(por_rol.decide("pruebas", cmd("pytest -q")))

    def test_el_hook_de_direccion_se_aparta_ante_un_subagente(self):
        self.assertIsNone(por_rol.decide("direccion", escribe("src/app.py", agent_type="desarrollo")))
        self.assertIsNotNone(por_rol.decide("pruebas", escribe("src/app.py", agent_type="pruebas")))

    def test_falla_cerrado_sin_argumento(self):
        r = subprocess.run([sys.executable, os.path.join(AQUI, "por_rol.py")], input=json.dumps(escribe("a.md")),
                           capture_output=True, text=True, timeout=30)
        self.assertIn('"deny"', r.stdout)


PLAN = """# Plan — Meta 001

## Fases

### Fase 8 · El aviso corto — ligera
### Fase 83 · La regla nueva — pesada
### 8.1 · Un ajuste de textos — ligera
### 83.7 · Hueso relleno en el panel — pesada
### Fase 9 · Sin peso escrito
### Fase 10 · Con guion corto - ligera

```
### Fase 11 · Un ejemplo dentro de un bloque — ligera
```
"""
TAREAS = """Plan autorizado por el autor el 2026-12-21.

- [x] **Fase 83 · La regla nueva.** Criterio: *el del plan.*
- [ ] **83.7 · Hueso relleno en el panel.** Criterio: *el del plan.*
"""
M = por_rol.MODELOS


class Lanzamientos(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.base = self.dir.name.replace("\\", "/")
        os.makedirs(os.path.join(self.base, "specs", "001-x"))
        for nombre, texto in (("memory.md", "- Spec activo: `specs/001-x/`.\n"),
                              ("specs/001-x/plan.md", PLAN), ("specs/001-x/tasks.md", TAREAS)):
            with open(os.path.join(self.base, nombre), "w", encoding="utf-8") as f:
                f.write(texto)
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()
        os.environ.pop("CLAUDE_PROJECT_DIR", None)  # la raiz sale del cwd del JSON

    def tearDown(self):
        self.env.stop()
        self.dir.cleanup()

    def lanza(self, prompt, model=None, tipo="desarrollo", herramienta="Agent"):
        entrada = {"prompt": prompt, "subagent_type": tipo, "description": "x"}
        if model:
            entrada["model"] = model
        return por_rol.decide("direccion", {"tool_name": herramienta, "tool_input": entrada, "cwd": self.base})

    def test_cada_paso_con_su_modelo_pasa(self):
        for prompt, model in [("Fase: 83 · Paso: implementa", M["implementa"]),
                              ("Fase: 83 · Paso: verifica\nmira la nota", M["verifica"]),
                              ("Fase: 8 · Paso: ligera", M["ligera"]), ("Fase: 83.7 · Paso: respaldo", M["ligera"]),
                              ("Fase: 8.1 · Paso: encargo\nfalta X", M["verifica"]),
                              ("Fase: 83 · Paso: encargo", M["ligera"]), ("Paso: cerrar", M["verifica"])]:
            self.assertIsNone(self.lanza(prompt, model), prompt)

    def test_sin_contrato_sin_model_o_con_otro_modelo_niega(self):
        self.assertIn("primera linea", self.lanza("/fase 83 implementa", M["implementa"]))
        self.assertIn("Falta `model`", self.lanza("Fase: 83 · Paso: implementa"))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: verifica", "haiku"))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: dale", M["ligera"]))
        self.assertIsNotNone(self.lanza("Paso: implementa", M["implementa"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: cerrar", M["verifica"]))

    def test_el_paso_tiene_que_ser_del_peso_de_la_fase(self):
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: ligera", M["ligera"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: implementa", M["implementa"]))
        self.assertIsNotNone(self.lanza("Fase: 8 · Paso: respaldo", M["ligera"]))

    def test_una_pesada_sin_marcar_no_va_como_encargo(self):
        self.assertIn("implementa", self.lanza("Fase: 83.7 · Paso: encargo", M["ligera"]))

    def test_cerrar_nunca_con_el_modelo_de_implementa(self):
        with mock.patch.dict(por_rol.MODELOS, {"implementa": "fable", "ligera": "sonnet", "verifica": "sonnet"}):
            self.assertIsNotNone(self.lanza("Paso: cerrar", "fable"))
            self.assertIsNone(self.lanza("Paso: cerrar", "sonnet"))
        with mock.patch.dict(por_rol.MODELOS, {"implementa": "opus", "ligera": "opus", "verifica": "opus"}):
            self.assertIsNone(self.lanza("Paso: cerrar", "opus"))

    def test_el_id_coincide_exacto(self):
        # 8 es ligera; 83 y 8.1 no se confunden con ella, ni 83.7 con 83
        self.assertIsNone(self.lanza("Fase: 8 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 8.1 · Paso: ligera", M["ligera"]))
        self.assertIsNotNone(self.lanza("Fase: 83 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 83.7 · Paso: implementa", M["implementa"]))

    def test_sin_peso_cuenta_como_pesada_y_lo_dice(self):
        self.assertIsNone(self.lanza("Fase: 9 · Paso: implementa", M["implementa"]))
        self.assertIn("peso valido", self.lanza("Fase: 9 · Paso: ligera", M["ligera"]))
        self.assertIn("peso valido", self.lanza("Fase: 10 · Paso: ligera", M["ligera"]))  # «-» no es «—»

    def test_lo_de_un_bloque_de_codigo_no_cuenta_y_la_fase_que_falta_tampoco(self):
        self.assertIn("no encontre", self.lanza("Fase: 11 · Paso: ligera", M["ligera"]))
        self.assertIsNone(self.lanza("Fase: 12 · Paso: implementa", M["implementa"]))

    def test_un_id_repetido_niega(self):
        with open(os.path.join(self.base, "specs/001-x/plan.md"), "a", encoding="utf-8") as f:
            f.write("### 8.1 · Otra vez — pesada\n")
        self.assertIn("2 veces", self.lanza("Fase: 8.1 · Paso: ligera", M["ligera"]))

    def test_sin_plan_o_sin_spec_activo_niega(self):
        os.remove(os.path.join(self.base, "specs/001-x/plan.md"))
        self.assertIn("No pude revisar", self.lanza("Fase: 83 · Paso: implementa", M["implementa"]))
        with open(os.path.join(self.base, "memory.md"), "w", encoding="utf-8") as f:
            f.write("- Ningun spec activo.\n")
        self.assertIn("Spec activo", self.lanza("Fase: 83 · Paso: implementa", M["implementa"]))
        self.assertIsNone(self.lanza("Paso: cerrar", M["ligera"]))  # cerrar no lee el plan

    def test_solo_sus_subagentes_con_o_sin_prefijo(self):
        self.assertIsNone(self.lanza("Fase: 83 · Paso: implementa", M["implementa"], tipo="metodo:desarrollo"))
        self.assertIsNone(self.lanza("/planear 001-x", tipo="planificacion"))
        self.assertIsNotNone(self.lanza("haz la fase 83", M["implementa"], tipo="general-purpose"))
        self.assertIsNotNone(self.lanza("haz la fase 83", M["implementa"], tipo=None))
        self.assertIsNotNone(por_rol.decide("desarrollo", {"tool_name": "Agent", "cwd": self.base,
                                                           "tool_input": {"subagent_type": "pruebas"}}))

    def test_por_sendmessage_no_va_una_fase(self):
        msg = lambda texto: {"tool_name": "SendMessage", "cwd": self.base, "tool_input": {"to": "a1", "message": texto}}
        self.assertIsNotNone(por_rol.decide("direccion", msg("Fase: 83 · Paso: verifica")))
        self.assertIsNone(por_rol.decide("direccion", msg("¿ya terminaste?")))


if __name__ == "__main__":
    unittest.main()
