import tarfile
import zipfile
from pathlib import Path

from utils.file_handler import FileHandler


def test_extract_zip_keeps_members_inside_destination(tmp_path: Path) -> None:
    archive = tmp_path / "safe.zip"
    destination = tmp_path / "output"
    with zipfile.ZipFile(archive, "w") as zip_file:
        zip_file.writestr("nested/file.txt", "safe")

    assert FileHandler().extract_archive(archive, destination) is True
    assert (destination / "nested/file.txt").read_text() == "safe"


def test_extract_zip_rejects_path_traversal(tmp_path: Path) -> None:
    archive = tmp_path / "unsafe.zip"
    destination = tmp_path / "output"
    outside = tmp_path / "escaped.txt"
    with zipfile.ZipFile(archive, "w") as zip_file:
        zip_file.writestr("../escaped.txt", "must not be written")

    assert FileHandler().extract_archive(archive, destination) is False
    assert not outside.exists()


def test_extract_tar_rejects_path_traversal(tmp_path: Path) -> None:
    archive = tmp_path / "unsafe.tar"
    destination = tmp_path / "output"
    outside = tmp_path / "escaped.txt"
    payload = tmp_path / "payload.txt"
    payload.write_text("must not be written")
    with tarfile.open(archive, "w") as tar_file:
        tar_info = tarfile.TarInfo("../../escaped.txt")
        tar_info.size = payload.stat().st_size
        with payload.open("rb") as file_handle:
            tar_file.addfile(tar_info, file_handle)

    assert FileHandler().extract_archive(archive, destination) is False
    assert not outside.exists()


def test_extract_tar_rejects_symlink_members(tmp_path: Path) -> None:
    archive = tmp_path / "unsafe-link.tar"
    destination = tmp_path / "output"
    with tarfile.open(archive, "w") as tar_file:
        link = tarfile.TarInfo("link")
        link.type = tarfile.SYMTYPE
        link.linkname = "/etc/passwd"
        tar_file.addfile(link)

    assert FileHandler().extract_archive(archive, destination) is False
    assert not (destination / "link").exists()
