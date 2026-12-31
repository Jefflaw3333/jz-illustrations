from pathlib import Path
import hashlib
import re
import unittest


REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "jz-illustrations"

APPROVED_CHARACTER_ASSET_SHA256 = {
    "assets/characters/jeff/jeff-identity.png": "c47be6d76707942be4b6068ab46ab9e0a8556e16b05c1cc112302bfaef0f5533",
    "assets/characters/jeff/jeff-action-operate.png": "f4f0823848e9e7c93d82b873bdab92bd67087665a5e51ec663bfe241124e913e",
    "assets/characters/jeff/jeff-action-explain.png": "69cb903edaafef30e46031a7552da2e37229450e8a608f7f01a7099756501e0a",
    "assets/characters/jeff/jeff-cantonese-label.png": "87cfc61c2d3f87371afc2524e8fbcaefaf7477b4d30fb928bce83a879d2bc3bd",
    "assets/characters/zita/zita-identity.png": "a4088350503b814930fac46a7a7376c86468fcbbb30352501e72450cade9cc13",
    "assets/characters/zita/zita-action-observe.png": "8a0a5bf3b8c441b2a2e4a92277f4ad8011bca3de7424341fade0ca79528c480b",
    "assets/characters/zita/zita-action-react.png": "74dd6b0c9edbe2dc4fd6b0cd2a13551f4a55876bfb0abe990ee52f424bf69f58",
    "assets/characters/zita/zita-transparent.png": "095a88fda8a7933a385249d227cae81c245ae6a03139981dafb7e33a6cdd13d9",
}

def read(relative: str) -> str:
    path = SKILL / relative
    if not path.is_file():
        raise AssertionError(f"missing {path}")
    return path.read_text(encoding="utf-8")


class JZSkillContractTests(unittest.TestCase):
    def test_skill_directory_exists(self):
        self.assertTrue(SKILL.is_dir(), f"missing {SKILL}")

    def test_frontmatter_name_and_triggers(self):
        skill = read("SKILL.md")
        self.assertRegex(skill, r"(?m)^name: jz-illustrations$")
        for trigger in (
            "JZ skill",
            "jz skill",
            "JZ配图",
            "jz配图",
            "JEFF 配图",
            "zita 配图",
            "粤语文章配图",
            "正文配图",
            "文章插图",
            "shot list",
            "image editing",
            "改图",
        ):
            self.assertIn(trigger, skill)

    def test_ui_metadata(self):
        metadata = read("agents/openai.yaml")
        self.assertIn('display_name: "JZ Illustrations"', metadata)
        self.assertIn("$jz-illustrations", metadata)
        self.assertIn("allow_implicit_invocation: true", metadata)

    def test_character_contract_replaces_original_default(self):
        combined = "\n".join(
            read(path)
            for path in (
                "SKILL.md",
                "references/character-system.md",
                "references/prompt-template.md",
                "references/qa-checklist.md",
            )
        )
        for required in (
            "JEFF",
            "zita",
            "双主角",
            "彩色 Q 版",
            "不默认情侣化",
            "没有黑色小人",
            "不把小黑作为默认角色",
            "不把小黑作为备用角色",
            "不把小黑作为装饰",
            "不生成额外小黑",
        ):
            self.assertIn(required, combined)
        for removed_contract in (
            "默认视觉 IP 是“小黑”",
            "小黑必须参与",
            "小黑作为核心动作主体",
            "有小黑。",
        ):
            self.assertNotIn(removed_contract, combined)

    def test_protagonist_selection_follows_the_cognitive_anchor(self):
        combined = "\n".join(
            read(path)
            for path in (
                "SKILL.md",
                "references/character-system.md",
                "references/prompt-template.md",
            )
        )
        for required in (
            "按当前认知锚点选择",
            "JEFF 单人",
            "zita 单人",
            "JEFF 与 zita 双人互动",
        ):
            self.assertIn(required, combined)

    def test_visual_dna_contract(self):
        combined = "\n".join(
            read(path)
            for path in (
                "SKILL.md",
                "references/style-dna.md",
                "references/prompt-template.md",
                "references/qa-checklist.md",
            )
        )
        for required in (
            "16:9 横版",
            "纯白背景",
            "黑色细线手绘",
            "轻微抖动",
            "大量留白",
            "少量红、橙、蓝批注",
        ):
            self.assertIn(required, combined)

    def test_cantonese_contract(self):
        combined = read("SKILL.md") + "\n" + read("references/prompt-template.md")
        for token in ("简体字为主", "自然粤语", "喺", "唔", "咗", "啲", "嚟", "冇"):
            self.assertIn(token, combined)
        self.assertIn("专有名词", combined)
        self.assertIn("技术术语", combined)

    def test_default_cantonese_labels_are_reviewed_individually(self):
        for relative in (
            "SKILL.md",
            "references/prompt-template.md",
            "references/qa-checklist.md",
        ):
            content = read(relative)
            for required in (
                "逐条审读每个默认标签",
                "纯中性名词",
                "短语式标签",
                "广州人自然会讲的粤语",
            ):
                self.assertIn(required, content, f"{relative}: {required}")

    def test_character_assets_are_bundled(self):
        for relative, expected_hash in APPROVED_CHARACTER_ASSET_SHA256.items():
            image = SKILL / relative
            self.assertTrue(image.is_file(), f"missing {relative}")
            self.assertGreater(image.stat().st_size, 50_000, relative)
            data = image.read_bytes()
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", relative)
            actual_hash = hashlib.sha256(data).hexdigest()
            self.assertEqual(actual_hash, expected_hash, relative)

    def test_forward_scenarios_include_an_explicit_jeff_only_case(self):
        scenarios = (REPO / "tests" / "forward-test-scenarios.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("JEFF 单人正文配图", scenarios)
        self.assertIn("Across the seven scenarios", scenarios)

    def test_root_notice_describes_the_jz_adaptation(self):
        notice = (REPO / "NOTICE.md").read_text(encoding="utf-8")
        self.assertIn("JZ Illustrations", notice)
        self.assertIn("Ian Xiaohei Illustrations", notice)
        self.assertIn("examples/images/", notice)
        self.assertIn("jz-illustrations/assets/examples/", notice)
        self.assertNotIn("ian-xiaohei-illustrations/assets/examples/", notice)

    def test_required_files_and_attribution(self):
        for relative in (
            "LICENSE",
            "NOTICE.md",
            "references/style-dna.md",
            "references/character-system.md",
            "references/composition-patterns.md",
            "references/prompt-template.md",
            "references/qa-checklist.md",
        ):
            self.assertTrue((SKILL / relative).is_file(), relative)
        notice = read("NOTICE.md")
        self.assertIn("Ian Xiaohei Illustrations", notice)
        self.assertIn("personal customized adaptation", notice)


if __name__ == "__main__":
    unittest.main()
