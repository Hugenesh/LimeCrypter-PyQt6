from __future__ import annotations

from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QPixmap
from PyQt6.QtWidgets import (
    QCheckBox, QComboBox, QDialog, QDialogButtonBox, QFileDialog, QFormLayout,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit, QMainWindow, QMessageBox,
    QPushButton, QSpinBox, QVBoxLayout, QWidget, QProgressBar
)

from core.analysis import inspect_file
from core.builder import build_pyinstaller
from core.security import create_integrity_manifest, encrypt_asset
from gui.theme import DARK_STYLE


class MetadataDialog(QDialog):
    def __init__(self, parent=None, values=None):
        super().__init__(parent)
        self.setWindowTitle("Assembly information")
        self.setMinimumWidth(440)
        form = QFormLayout(self)
        values = values or {}
        self.fields = {}
        for key, label in [
            ("title", "Title"), ("description", "Description"),
            ("product", "Product"), ("company", "Company"),
            ("copyright", "Copyright"), ("trademark", "Trademark"),
        ]:
            edit = QLineEdit(values.get(key, ""))
            self.fields[key] = edit
            form.addRow(label + ":", edit)
        version_row = QHBoxLayout()
        self.version = []
        for value in (1, 0, 0, 0):
            spin = QSpinBox(); spin.setRange(0, 65535); spin.setValue(value)
            self.version.append(spin); version_row.addWidget(spin)
        form.addRow("File version:", version_row)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject)
        form.addRow(buttons)

    def values(self):
        result = {key: field.text() for key, field in self.fields.items()}
        result["version"] = ".".join(str(x.value()) for x in self.version)
        return result


class IconDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Application icon")
        self.path = QLineEdit()
        self.preview = QLabel("No icon selected")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setMinimumHeight(110)
        browse = QPushButton("Browse…")
        browse.clicked.connect(self.choose)
        row = QHBoxLayout(); row.addWidget(self.path); row.addWidget(browse)
        layout = QVBoxLayout(self); layout.addLayout(row); layout.addWidget(self.preview)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

    def choose(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select icon", "", "Icon files (*.ico);;All files (*)")
        if path:
            self.path.setText(path)
            pixmap = QPixmap(path)
            self.preview.setPixmap(pixmap.scaled(96, 96, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Lime Crypter — PyQt6 Edition")
        self.setWindowIcon(QIcon())
        self.setFixedSize(590, 790)
        self.setStyleSheet(DARK_STYLE)
        self.metadata = {"title": "", "description": "", "product": "", "company": "", "copyright": "", "trademark": "", "version": "1.0.0.0"}
        self.icon_path = ""
        self._build_ui()
        self.statusBar().showMessage("Ready")

    def _build_ui(self):
        root = QWidget(); self.setCentralWidget(root)
        outer = QVBoxLayout(root); outer.setContentsMargins(18, 14, 18, 14); outer.setSpacing(10)
        header = QHBoxLayout()
        brand = QLabel("Lime Crypter"); brand.setObjectName("Brand")
        version = QLabel("PYQT6 EDITION"); version.setObjectName("Version")
        header.addWidget(brand); header.addStretch(); header.addWidget(version)
        outer.addLayout(header)

        # Compact, vertically stacked group-box workflow inspired by the original UI.
        self.file_group = QGroupBox("Select a file")
        f = QVBoxLayout(self.file_group)
        self.payload = QLineEdit(); self.payload.setPlaceholderText("Choose an EXE or Python entry-point…")
        browse = QPushButton("Browse…"); browse.clicked.connect(self.choose_payload)
        file_row = QHBoxLayout(); file_row.addWidget(self.payload); file_row.addWidget(browse)
        f.addLayout(self._labeled_row("-Payload:", file_row))
        self.command_enabled = QCheckBox("Optional build arguments")
        self.command = QLineEdit(); self.command.setEnabled(False); self.command.setPlaceholderText("Optional arguments passed to PyInstaller")
        self.command_enabled.toggled.connect(self.command.setEnabled)
        f.addWidget(self.command_enabled); f.addWidget(self.command)
        outer.addWidget(self.file_group)

        self.protect_group = QGroupBox("Protection options")
        p = QVBoxLayout(self.protect_group)
        self.obfuscation = QComboBox(); self.obfuscation.addItems(["Off", "Basic source cleanup", "Bytecode compilation"])
        p.addLayout(self._labeled_widget("-Python protection:", self.obfuscation))
        self.encrypt_assets = QCheckBox("Encrypt selected data asset with AES-256-GCM")
        self.encrypt_assets.toggled.connect(self._toggle_asset)
        p.addWidget(self.encrypt_assets)
        self.asset_path = QLineEdit(); self.asset_path.setEnabled(False); self.asset_path.setPlaceholderText("Optional asset file to encrypt")
        asset_browse = QPushButton("Browse…"); asset_browse.setEnabled(False); self.asset_browse = asset_browse
        asset_browse.clicked.connect(self.choose_asset)
        ar = QHBoxLayout(); ar.addWidget(self.asset_path); ar.addWidget(asset_browse); p.addLayout(ar)
        self.integrity = QCheckBox("Create SHA-256 integrity manifest")
        self.integrity.setChecked(True); p.addWidget(self.integrity)
        note = QLabel("Install/persistence and process-injection controls from the original are intentionally not included.")
        note.setObjectName("Note"); note.setWordWrap(True); p.addWidget(note)
        outer.addWidget(self.protect_group)

        self.output_group = QGroupBox("Output")
        o = QVBoxLayout(self.output_group)
        self.output = QLineEdit(); self.output.setPlaceholderText("Output folder / destination")
        out_browse = QPushButton("Browse…"); out_browse.clicked.connect(self.choose_output)
        orow = QHBoxLayout(); orow.addWidget(self.output); orow.addWidget(out_browse)
        o.addLayout(self._labeled_row("-Output:", orow))
        outer.addWidget(self.output_group)

        self.assembly_group = QGroupBox("Assembly")
        a = QHBoxLayout(self.assembly_group)
        info = QPushButton("Information"); info.clicked.connect(self.edit_information)
        icon = QPushButton("Icon"); icon.clicked.connect(self.edit_icon)
        a.addStretch(); a.addWidget(info); a.addSpacing(30); a.addWidget(icon); a.addStretch()
        outer.addWidget(self.assembly_group)

        self.build_group = QGroupBox("Build")
        b = QVBoxLayout(self.build_group)
        self.progress = QProgressBar(); self.progress.setRange(0, 0); self.progress.hide()
        self.build_button = QPushButton("Build / Protect"); self.build_button.setObjectName("BuildButton")
        self.build_button.clicked.connect(self.run_build)
        b.addWidget(self.progress); b.addWidget(self.build_button)
        outer.addWidget(self.build_group)
        outer.addStretch(1)

    def _labeled_row(self, label, row):
        wrap = QHBoxLayout(); text = QLabel(label); text.setMinimumWidth(100)
        wrap.addWidget(text); wrap.addLayout(row, 1); return wrap

    def _labeled_widget(self, label, widget):
        row = QHBoxLayout(); text = QLabel(label); text.setMinimumWidth(145)
        row.addWidget(text); row.addWidget(widget, 1); return row

    def choose_payload(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select input file", "", "Supported files (*.exe *.py);;Executables (*.exe);;Python files (*.py);;All files (*)")
        if path:
            self.payload.setText(path)
            if not self.output.text(): self.output.setText(str(Path(path).parent / "LimeCrypter-output"))

    def choose_asset(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select asset")
        if path: self.asset_path.setText(path)

    def choose_output(self):
        path = QFileDialog.getExistingDirectory(self, "Choose output folder")
        if path: self.output.setText(path)

    def _toggle_asset(self, enabled):
        self.asset_path.setEnabled(enabled); self.asset_browse.setEnabled(enabled)

    def edit_information(self):
        dialog = MetadataDialog(self, self.metadata)
        if dialog.exec(): self.metadata = dialog.values()

    def edit_icon(self):
        dialog = IconDialog(self)
        if dialog.exec(): self.icon_path = dialog.path.text()

    def _log(self, message):
        QMessageBox.information(self, "Lime Crypter", message)
        self.statusBar().showMessage(message.splitlines()[0], 8000)

    def run_build(self):
        source = Path(self.payload.text().strip())
        if not source.is_file():
            QMessageBox.warning(self, "Input required", "Choose an existing EXE or Python file first.")
            return
        outdir = Path(self.output.text().strip() or source.parent / "LimeCrypter-output")
        outdir.mkdir(parents=True, exist_ok=True)
        self.build_button.setEnabled(False); self.progress.show(); self.statusBar().showMessage("Working…")
        try:
            reports = []
            if self.integrity.isChecked():
                manifest_path = outdir / (source.name + ".integrity.json")
                data = create_integrity_manifest(str(source), str(manifest_path))
                reports.append(f"Integrity manifest: {manifest_path}\nSHA-256: {data['sha256']}")
            if self.encrypt_assets.isChecked():
                asset = Path(self.asset_path.text().strip())
                if not asset.is_file(): raise ValueError("Choose an existing asset file to encrypt.")
                encrypted = outdir / (asset.name + ".lcp")
                keyfile = outdir / (asset.name + ".key")
                encrypt_asset(str(asset), str(encrypted), str(keyfile))
                reports.append(f"Encrypted asset: {encrypted}\nKey file (store separately): {keyfile}")
            if source.suffix.lower() == ".py":
                result = build_pyinstaller(str(source), str(outdir), icon=self.icon_path or None, extra_args=self.command.text().strip())
                if result.returncode:
                    raise RuntimeError((result.stdout + "\n" + result.stderr)[-5000:])
                reports.append(f"PyInstaller output: {outdir}\n{result.stdout[-2000:]}")
            else:
                reports.append("Executable inspected and integrity-protected. This build does not repack or encrypt EXE code.")
                reports.extend(inspect_file(str(source))["findings"])
            reports.append("\nAssembly metadata entered in the Information dialog is retained in this project configuration; PyInstaller version-resource embedding is not yet enabled.")
            self._log("\n\n".join(reports))
        except Exception as exc:
            QMessageBox.critical(self, "Build failed", str(exc))
            self.statusBar().showMessage("Failed")
        finally:
            self.progress.hide(); self.build_button.setEnabled(True)
