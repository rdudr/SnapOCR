[Setup]
AppName=SnapOCR
AppVersion=1.0
DefaultDirName={autopf}\SnapOCR
DefaultGroupName=SnapOCR
OutputDir=dist
OutputBaseFilename=SnapOCR-Setup
Compression=lzma
SolidCompression=yes
SetupIconFile=icon.ico
DisableProgramGroupPage=yes

[Files]
Source: "dist\SnapOCR.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "tesseract-installer.exe"; DestDir: "{tmp}"; Flags: ignoreversion skipifsourcedoesntexist

[Icons]
Name: "{group}\SnapOCR"; Filename: "{app}\SnapOCR.exe"; IconFilename: "{app}\SnapOCR.exe"
Name: "{group}\Uninstall SnapOCR"; Filename: "{uninstallexe}"
Name: "{autodesktop}\SnapOCR"; Filename: "{app}\SnapOCR.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop icon"; GroupDescription: "Additional icons:"

[Run]
; Run the Tesseract installer silently if it was bundled
Filename: "{tmp}\tesseract-installer.exe"; Parameters: "/SILENT"; StatusMsg: "Installing Tesseract OCR Engine (Required Dependencies)..."; Flags: skipifdoesntexist
; Run the app
Filename: "{app}\SnapOCR.exe"; Description: "Launch SnapOCR"; Flags: nowait postinstall skipifdoesntexist

[Code]
var
  HotkeyPage: TInputQueryWizardPage;

procedure InitializeWizard;
begin
  HotkeyPage := CreateInputQueryPage(wpSelectTasks,
    'Configure Hotkey', 'Choose your preferred global shortcut key for SnapOCR.',
    'Please enter the shortcut key you want to use to take a snapshot (e.g., alt+shift+t or ctrl+shift+s):');
  HotkeyPage.Add('Hotkey:', False);
  HotkeyPage.Values[0] := 'alt+shift+t';
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  ConfigFile: String;
  JsonContent: String;
begin
  if CurStep = ssPostInstall then
  begin
    ConfigFile := ExpandConstant('{app}\config.json');
    JsonContent := '{"hotkey": "' + HotkeyPage.Values[0] + '"}';
    SaveStringToFile(ConfigFile, JsonContent, False);
  end;
end;
