"""Build and statically verify the two distribution archives (standard library only)."""
from pathlib import Path, PurePosixPath
import json, re, zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

for edition in ("chatgpt", "gemini"):
    src = ROOT / "editions" / edition
    files = {p.relative_to(src).as_posix(): p for p in src.rglob("*") if p.is_file()}
    required = {"README.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "assets/logo.png", "assets/icon.png"}
    assert required <= files.keys()
    skills = [p for p in files if p.endswith("SKILL.md")]
    assert len(skills) == (10 if edition == "chatgpt" else 1)
    for name, path in files.items():
        assert not path.is_symlink()
        assert ".." not in PurePosixPath(name).parts
        if name.endswith((".md", ".json", ".yaml", ".svg")):
            body = path.read_text(encoding="utf-8")
            assert not re.search(r"(?:ghp_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9]{30,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----)", body), name
        if name.endswith("SKILL.md"):
            assert body.startswith("---\n") and "\ndescription:" in body and "\nname:" in body, name
            for ref in re.findall(r"`((?:\.\./|references/)[^`\s]+\.md)`", body):
                target = (path.parent / ref).resolve()
                assert target.is_relative_to(src.resolve()) and target.is_file(), (name, ref)
    if edition == "chatgpt":
        manifest = json.loads(files["plugin.json"].read_text())
        compatibility = json.loads(files[".codex-plugin/plugin.json"].read_text())
        interface = manifest["extensions"]["com.openai"]["interface"]
        assert len(interface["shortDescription"]) <= 30
        assert manifest["name"] == compatibility["name"] == "roast-my-idea"
        assert manifest["version"] == compatibility["version"]
        assert interface == compatibility["interface"]
        assert "author" in manifest and "email" not in manifest["author"]
        assert ".app.json" not in files
        assert not manifest.get("apps") and not manifest["extensions"]["com.openai"].get("apps")
        for key in ("logo", "composerIcon"):
            assert (src / interface[key]).is_file()
    else:
        assert "SKILL.md" in files
    archive = DIST / f"roast-my-idea-{edition}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, path in sorted(files.items()):
            z.write(path, name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == files.keys()
    print(f"{edition}: {len(files)} files, {len(skills)} skills; static package checks passed")
