import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const websiteDir = path.resolve(__dirname, '..', 'website');
let currentPort = process.env.PORT ? parseInt(process.env.PORT, 10) : 3001;

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.cjs': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.wasm': 'application/wasm',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon',
  '.webm': 'video/webm',
  '.mp3': 'audio/mpeg',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf',
  '.bcmap': 'application/octet-stream',
  '.pfb': 'application/octet-stream',
  '.exe': 'application/vnd.microsoft.portable-executable',
  '.apk': 'application/vnd.android.package-archive',
};

const server = http.createServer((req, res) => {
  let reqPath = decodeURI(req.url.split('?')[0]);
  if (reqPath === '/' || reqPath === '') reqPath = '/index.html';
  if (reqPath.endsWith('/')) reqPath += 'index.html';

  let filePath = path.join(websiteDir, reqPath);

  // Security: prevent path traversal
  if (!filePath.startsWith(websiteDir)) {
    res.writeHead(403);
    res.end('Access Denied');
    return;
  }

  const serveFile = (targetPath) => {
    fs.stat(targetPath, (err, stats) => {
      if (err) {
        res.writeHead(404, { 'Content-Type': 'text/html' });
        res.end('<h1>404 Not Found</h1><p><a href="/">Return to Website</a></p>');
        return;
      }

      if (stats.isDirectory()) {
        serveFile(path.join(targetPath, 'index.html'));
        return;
      }

      const ext = path.extname(targetPath).toLowerCase();
      const contentType = mimeTypes[ext] || 'application/octet-stream';

      // Support streaming for large downloads (exe, apk)
      res.writeHead(200, {
        'Content-Type': contentType,
        'Content-Length': stats.size,
        'Accept-Ranges': 'bytes',
        'Cache-Control': 'no-cache',
      });

      const stream = fs.createReadStream(targetPath);
      stream.pipe(res);
    });
  };

  serveFile(filePath);
});

function startServer(p) {
  server.listen(p, () => {
    console.log(`\n🌐 Paperweight Official Website & Download Portal`);
    console.log(`🚀 Serving live at: http://localhost:${p}/`);
    console.log(`🎬 Promotional Video Theater: http://localhost:${p}/video.html`);
    console.log(`📦 Downloads:`);
    console.log(`   - Windows EXE: http://localhost:${p}/downloads/Paperweight-Setup-0.2.36.exe`);
    console.log(`   - Android APK: http://localhost:${p}/downloads/Paperweight-v0.2.36.apk`);
    console.log(`\nPress Ctrl+C to stop.`);
  });
}

server.on('error', (err) => {
  if (err.code === 'EADDRINUSE') {
    console.log(`Port ${currentPort} is busy, trying ${currentPort + 1}...`);
    currentPort += 1;
    startServer(currentPort);
  } else {
    throw err;
  }
});

startServer(currentPort);
