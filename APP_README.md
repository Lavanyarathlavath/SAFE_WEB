# SAFE-Web Browser Comparison App

A professional, Apple-style web application for comparing browser performance, privacy, security, and sustainability.

## Features

✨ **Clean, Modern UI** - Apple-inspired design with smooth animations  
📊 **Browser Rankings** - See which browsers perform best  
⚡ **AI Impact Analysis** - Understand how AI searches affect energy consumption  
🔄 **Side-by-Side Comparison** - Compare any two browsers directly  
📱 **Responsive Design** - Works on desktop, tablet, and mobile  

## Quick Start

### Option 1: Launch Script (Easiest)
```bash
./launch_app.sh
```

### Option 2: Manual Launch
```bash
source venv/bin/activate
python app.py
```

Then open your browser to: **http://localhost:5000**

## What You'll See

### 1. Hero Section
- Clean headline and subtitle
- Purple gradient background (Apple-style)

### 2. AI Impact Card
- Shows the energy multiplier (3.11x)
- Based on real test data

### 3. Browser Rankings
- All 7 browsers ranked by energy efficiency
- Visual bars for Privacy, Security, Sustainability scores
- Hover effects for interactivity

### 4. Comparison Tool
- Select any two browsers
- See side-by-side stats
- Winner automatically highlighted in green

## Technology Stack

**Backend:**
- Flask (Python web framework)
- SQLite (database)
- Flask-CORS (API access)

**Frontend:**
- Pure HTML/CSS/JavaScript
- No frameworks (lightweight and fast)
- Apple-inspired design system

## API Endpoints

- `GET /api/browsers` - Get all browser stats
- `GET /api/comparison` - Get AI vs Non-AI comparison
- `GET /api/browser/<name>` - Get detailed stats for one browser

## Design Philosophy

This app follows Apple's design principles:

1. **Simplicity** - Clean, uncluttered interface
2. **Clarity** - Information is easy to understand
3. **Depth** - Subtle shadows and animations add dimension
4. **Consistency** - Uniform spacing, colors, and typography
5. **Responsiveness** - Adapts to any screen size

## File Structure

```
safe_web_project/
├── app.py                 # Flask backend API
├── launch_app.sh          # Launch script
├── static/
│   ├── index.html         # Main page
│   ├── styles.css         # Apple-style CSS
│   └── app.js             # Dynamic functionality
└── results/database/
    └── safe_web.db        # Your test data
```

## Customization

### Change Colors
Edit `static/styles.css` - look for the gradient colors:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add More Metrics
Edit `app.py` to add new API endpoints, then update `app.js` to display them.

### Modify Rankings
The ranking algorithm is in `app.js` function `determineWinner()`.

## Browser Support

✅ Chrome, Firefox, Safari, Edge (latest versions)  
✅ Mobile browsers (iOS Safari, Chrome Mobile)  
⚠️ IE11 not supported (uses modern CSS)

## Performance

- **Load time:** < 1 second
- **API response:** < 100ms
- **Smooth animations:** 60fps
- **Lightweight:** No heavy frameworks

## Troubleshooting

**Port 5000 already in use?**
```bash
# Edit app.py and change the port:
app.run(debug=True, port=5001)
```

**Database not found?**
Make sure you're running from the project directory where `results/database/safe_web.db` exists.

**CORS errors?**
Flask-CORS is installed and configured. If issues persist, check browser console.

## Credits

Built for SAFE-Web Research Project  
Based on 1,540 real browser tests  
Design inspired by Apple's web design principles
