# Pipeline
`scripts/mb run EP --mode A` = validate → script/storyboard → assets → voice → scenes → render → subtitles → assemble → qc. Each stage hash-resumable (`pipeline/common/state.py`).
New episode: `scripts/mb init-episode episode-002 --title "..."`; edit `episodes/episode-002/{episode.toml,scenes.py}`; `scripts/mb run episode-002 --mode A`.
Locked identity: `references/bible/`, `characters/*/spec.toml`.
