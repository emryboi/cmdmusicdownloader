<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Cmd Music Downloader</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #121212; color: #f0f0f0; line-height: 1.6; padding: 20px; }
        h1, h2, h3 { color: #ff00ff; }
        code { background-color: #222; padding: 2px 6px; border-radius: 4px; }
        pre { background-color: #222; padding: 10px; border-radius: 6px; overflow-x: auto; }
        a { color: #ff8c00; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>

<h1>Cmd Music Downloader</h1>

<p>Cmd Music Downloader is a terminal-based YouTube audio downloader written in Python. It allows users to search for songs on YouTube, select from multiple results, and download them as MP3 files with a simple and interactive interface.</p>

<h2>Features</h2>
<ul>
    <li>Search for songs on YouTube.</li>
    <li>Select from multiple search results using arrow keys.</li>
    <li>Download audio in MP3 format using FFmpeg.</li>
    <li>Interactive and user-friendly terminal interface.</li>
    <li>Language selection (English / Turkish).</li>
    <li>Automatic FFmpeg check and optional installation.</li>
    <li>Downloads saved directly to the user's Downloads folder.</li>
    <li>Fun download success animation.</li>
</ul>

<h2>Installation</h2>
<pre><code>pip install yt-dlp colorama</code></pre>

<h2>Usage</h2>
<pre><code>python main.py</code></pre>

<p>Then follow the on-screen prompts to select language, search for songs, and download.</p>

<h2>Keyboard Controls</h2>
<ul>
    <li>↑ / ↓ : Navigate through options.</li>
    <li>Enter : Confirm selection.</li>
    <li>ESC : Exit selection (if implemented).</li>
</ul>

<h2>Dependencies</h2>
<ul>
    <li><a href="https://www.python.org/">Python</a> 3.8 or higher</li>
    <li><a href="https://github.com/yt-dlp/yt-dlp">yt-dlp</a></li>
    <li><a href="https://pypi.org/project/colorama/">colorama</a></li>
    <li><a href="https://ffmpeg.org/">FFmpeg</a></li>
</ul>

<h2>Notes</h2>
<ul>
    <li>Ensure your terminal supports UTF-8 characters for proper display of emojis and banner.</li>
    <li>The program works on Windows, Linux, and macOS.</li>
    <li>Downloads are saved automatically to the user's default Downloads folder.</li>
</ul>

<h2>License</h2>
<p>This project is free to use and modify. No warranty is provided.</p>

</body>
</html>