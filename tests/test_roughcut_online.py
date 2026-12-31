import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from publish_online_index import DEFAULT_HOST_VERSION_RANGE, host_range


class RoughcutReleaseTests(unittest.TestCase):
    def test_new_hosts_only_raise_their_own_minimum_desktop(self):
        baseline = DEFAULT_HOST_VERSION_RANGE
        self.assertEqual(baseline, ">=0.6.1123, <0.8.0")
        packages = json.loads((ROOT / "catalog/packages.json").read_bytes())["packages"]
        changed = {row["name"]: host_range(row, baseline) for row in packages
                   if host_range(row, baseline) != baseline}
        roughcut = next(row for row in packages if row["name"] == "story-trailer-roughcut")
        self.assertEqual(roughcut["hosts"], ["manduo-roughcut"])
        self.assertEqual(changed, {
            "story-trailer-roughcut": baseline + ", >=0.6.1231",
            "event-recap-fast": baseline + ", >=0.6.1231",
            "highlight-cinematic": baseline + ", >=0.6.1231",
            "interview-soundbite": baseline + ", >=0.6.1231",
            "minimal-product-reel": baseline + ", >=0.6.1231",
            "vlog-storyteller": baseline + ", >=0.6.1231",
            "video-person-edit": baseline + ", >=0.7.105",
        })
