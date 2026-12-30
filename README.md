# SubmitKit

**Stop wrong file names, duplicate versions, and missing subjects before your team submits.**

SubmitKit is a zero-dependency Python CLI that validates student team submissions against a naming convention, catches empty/duplicate files, checks required subjects, and generates a submission manifest.

Built from a real problem: coordinating an 11-member first-year engineering group across five subjects, where files arrived as `final final v2.pdf`, versions were unclear, and the tracker did not match the Drive folder.

## Quick start

```bash
git clone https://github.com/Adarsh51/submitkit.git
cd submitkit
python submitkit.py check examples/sample-submissions
python submitkit.py check path/to/submissions --manifest
python submitkit.py init path/to/submissions   # creates submitkit.json you can edit
```

Expected naming format:

```text
SUBJECT_RollNo_Name_TaskName_vNN.ext
PPS_R38_Harsh_RegistrationModule_v01.c
```

## What it checks

- File name matches the configured pattern
- Subject code is in your allowed list
- Version is not `v00`
- Same subject + roll + task is not submitted twice
- File is not empty
- Required subjects are present (configurable)
- Optional `manifest.md` / `manifest.json` for the team leader

## Configuration

Run `init`, then edit `submitkit.json`: change `subjects`, `required_subjects`, `roster` (map roll numbers to expected student names, see `examples/roster-submitkit.json`), or the regex `pattern` for your college/team.

## Roadmap

- [ ] Web checker (drag-and-drop, no install)
- [ ] Presets for common Indian college subject codes
- [ ] Hindi documentation
- [ ] Roll-number + name roster validation
- [ ] GitHub Action to check submissions in a repo

## Contributing

First-time contributors are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and issues labelled `good first issue`.

## License

MIT — see [LICENSE](LICENSE).
