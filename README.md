# ⚡ AutoClicker

**🇹🇷 Türkçe: [README.tr.md](README.tr.md)**

A free, open-source auto clicker for Windows. It clicks for you until you stop it, or records a sequence of clicks and repeats it.

## [⬇️ Download AutoClicker.exe](https://github.com/OzanSandikcioglu/AutoClicker/releases/latest/download/AutoClicker.exe)

One file, nothing to install. Windows only.

## How to use

1. Open `AutoClicker.exe` and answer **Yes** when Windows asks for permission. Some games ignore clicks without it.
2. Choose the interval, click type and mouse button.
3. Put the pointer on your target and press **F6**. Press it again to stop.

**To repeat a sequence of clicks:** press **F5**, click the places you want in order, press **F5** again, then **F6** to play it. A red frame around the screen shows that recording is on. Playback moves the real pointer, so stop it with **F6**. Patterns are forgotten when you close the app.

Both hotkeys can be changed in the window, to another key or a mouse side button.

## Features

- Single click, double click or hold, with the left, right or middle button
- Intervals from hours down to milliseconds
- Pattern recording, repeated until you stop it or for a set time
- Keeps the PC awake while it runs
- Six languages, dark and light theme

## Troubleshooting

- **"Windows protected your PC":** the app is not code signed, so Windows does not recognise it. Click **More info**, then **Run anyway**.
- **Antivirus flags it or the file disappears:** auto clickers are often flagged. Look in **Windows Security → Protection history**. If you trust the app you can restore it there, or build it yourself.
- **It does not click in a game:** try borderless window mode. Games with kernel-level anti-cheat may block simulated clicks completely.
- **"Failed to load Python DLL":** you have an old version. Download the current one above.

## Build from source

Needs Windows and Python 3.10 or newer.

```bash
git clone https://github.com/OzanSandikcioglu/AutoClicker.git
cd AutoClicker
pip install -r requirements.txt
python auto_clicker.py
```

Run `build.bat` to create `dist/AutoClicker.exe`.

## License

[MIT](LICENSE)
