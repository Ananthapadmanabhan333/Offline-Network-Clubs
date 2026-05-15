# CONCLAVE: Experience & Design System

## UX Philosophy: "Calm Technology"
CONCLAVE's digital interface exists only to facilitate the offline experience. We follow these principles:
1. **Anti-Addictive**: No infinite scrolls, no "likes," no notification badges.
2. **High Information Density**: Key information (Entry Key, Seating, Profile) is delivered with zero friction.
3. **Low Cognitive Load**: Dark themes, large whitespace, and premium typography to reduce eye strain and anxiety.

---

## Visual Language
- **Palette**: `Deep Charcoal (#121212)`, `Luxe Gold (#D4AF37)`, `Ghost White (#F8F8F8)`.
- **Typography**: Inter (Body), Playfair Display (Headers).
- **Material**: Glassmorphism (Backdrop blur with low-alpha white borders).

---

## Core CSS Variables (`theme.css`)
```css
:root {
  --bg-primary: #0A0A0A;
  --bg-secondary: #1A1A1A;
  --accent-gold: #D4AF37;
  --text-main: #E0E0E0;
  --text-muted: #888888;
  --glass-bg: rgba(255, 255, 255, 0.03);
  --glass-border: rgba(255, 255, 255, 0.1);
  --font-serif: 'Playfair Display', serif;
  --font-sans: 'Inter', sans-serif;
}

.glass-card {
  background: var(--glass-bg);
  backdrop-filter: blur(12px);
  border: 1px solid var(--glass-border);
  border-radius: 24px;
  padding: 2rem;
  box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.btn-primary {
  background: var(--accent-gold);
  color: #000;
  font-family: var(--font-sans);
  font-weight: 600;
  padding: 1rem 2rem;
  border-radius: 50px;
  text-transform: uppercase;
  letter-spacing: 2px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 20px rgba(212, 175, 55, 0.3);
}
```

---

## Interaction Model: The "Threshold Ritual"
When a member arrives at an event:
1. **Digital Key**: App shows a dynamic QR code (The Key).
2. **Surrender**: Tapping "Enter" triggers a prompt: *"You are now entering the Void. Please place your device in the provided pouch."*
3. **NFC Handshake**: The staff scans the pouch, unlocking the member's event status in the system.
4. **Physical Presence**: The app enters "Deep Mode," showing only a minimalist emergency contact screen.

---

## Seating Discovery
Once inside, the member receives a physical card (printed on-demand at check-in) or checks a centralized "Archive Board." The app will NOT show seating to discourage pre-event "scoping."
