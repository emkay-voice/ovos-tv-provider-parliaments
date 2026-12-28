# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Parliaments' own television for ovos-media-provider-tv, live, each from its own server and unchanged.

Most of them say themselves on what conditions their pictures may be used (channels.json has the page, README.md says what we read
there, and for whom we found none). Off until the user has read it (`terms`). The user's own country comes first. What is on comes from the
television's guide, for those it knows.
"""
import json
from pathlib import Path

from ovos_media_provider_tv.provider import STREAM, Channel, TVProvider

HERE = Path(__file__).parent


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


class ParliamentsProvider(TVProvider):
    name, title = "parliaments", "Parliaments"
    terms = read("terms.json")

    def channels(self, lang, country):
        says = read("says.json")
        says = says.get(lang) or says["en-US"]
        rows = sorted(read("channels.json"), key=lambda c: c["country"] != country)
        return [Channel(id=c["id"], name=c["name"], kind=STREAM, sender=c["sender"], why=c["why"], url=c["url"], site=c["site"],
                        says=c["names"] + ([says[c["id"]]] if c["id"] in says else []), any_language=False,
                        listing=(c["country"], c["listed"]) if c.get("listed") else ()) for c in rows]
