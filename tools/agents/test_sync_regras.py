"""Testes do sync_regras.py. Rode da raiz: python -I -m unittest discover -s tools/agents -v"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_regras  # noqa: E402

AQUI = pathlib.Path(__file__).resolve().parents[2]


class SyncRegrasTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        self.config = self.dir / "agents.config.json"
        self.config.write_text(json.dumps({
            "central": "central",
            "repositorios": [{"pasta": "api", "github": "dono/api"}, {"pasta": "app", "github": "dono/app"}],
        }), encoding="utf-8")
        for pasta in ("api", "app"):
            (self.dir / pasta).mkdir()
            (self.dir / pasta / "AGENTS.md").write_text(f"# AGENTS.md: {pasta}\n\nRegra local.\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def rodar(self, *args):
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            rc = sync_regras.main(["--config", str(self.config), "--repos-dir", str(self.dir), *args])
        return rc, saida.getvalue()

    def test_check_acusa_e_o_sync_corrige(self):
        rc, saida = self.rodar("--check")
        self.assertEqual(rc, 1)
        self.assertIn("VELHO   api", saida)
        self.assertIn("FALTA   app: sem lições", saida)

        rc, _ = self.rodar()
        self.assertEqual(rc, 0)
        agents = (self.dir / "api" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("Regra local.", agents, "o que é só do repositório fica")
        self.assertIn("regras-compartilhadas:inicio", agents)
        self.assertTrue((self.dir / "api" / "docs" / "agents" / "licoes.md").exists())
        hook = json.loads((self.dir / "api" / ".claude" / "settings.json").read_text(encoding="utf-8"))
        self.assertIn("../central/tools/agents/sync_regras.py --sessao --repo api",
                      hook["hooks"]["SessionStart"][0]["hooks"][0]["command"])

        rc, saida = self.rodar("--check")
        self.assertEqual(rc, 0, saida)

    def test_sync_duas_vezes_nao_muda_nada(self):
        self.rodar()
        antes = (self.dir / "app" / "AGENTS.md").read_text(encoding="utf-8")
        _, saida = self.rodar()
        self.assertEqual(antes, (self.dir / "app" / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertNotIn("gravado", saida)

    def test_crlf_do_checkout_nao_e_bloco_velho(self):
        self.rodar()
        agents = self.dir / "api" / "AGENTS.md"
        agents.write_bytes(agents.read_bytes().replace(b"\n", b"\r\n"))
        rc, saida = self.rodar("--check", "--repo", "api")
        self.assertEqual(rc, 0, saida)

    def test_lista_so_as_licoes_propostas(self):
        self.rodar()
        licoes = self.dir / "api" / "docs" / "agents" / "licoes.md"
        licoes.write_text(licoes.read_text(encoding="utf-8")
                          + "\n### 2026-12-16: nunca logar dado sensível\n- **Status:** proposta\n- **Fonte:** PR #1\n"
                          + "\n### 2026-12-10: outra\n- **Status:** recusada: só vale aqui (PR #2)\n",
                          encoding="utf-8")
        rc, saida = self.rodar("--licoes")
        self.assertEqual(rc, 0)
        self.assertIn("nunca logar dado sensível", saida)
        self.assertNotIn("outra", saida)
        self.assertNotIn("AAAA-MM-DD", saida, "o exemplo do formato não é lição")

    def test_sessao_cala_quando_em_dia_e_nunca_falha(self):
        self.rodar()
        rc, saida = self.rodar("--sessao")
        self.assertEqual((rc, saida), (0, ""))
        with contextlib.redirect_stdout(io.StringIO()):
            rc = sync_regras.main(["--sessao", "--config", str(self.dir / "nao-existe.json")])
        self.assertEqual(rc, 0, "sem config, o hook não pode travar a sessão")

    def test_repo_fora_da_config_e_erro(self):
        rc, saida = self.rodar("--check", "--repo", "outro")
        self.assertEqual(rc, 2)
        self.assertIn("outro", saida)


if __name__ == "__main__":
    unittest.main()
