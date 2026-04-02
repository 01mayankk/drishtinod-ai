# DrishtiNod AI - Frontend Interface 🎨

Welcome to the frontend documentation for DrishtiNod AI. The UI is designed to provide a premium AI startup feel—featuring dark themes, glassmorphism, dynamic animations, and a real-time dashboard.

## 🏗️ UI Architecture
The Next.js App Router structure enforces separation of concerns—routing, layout components, specialized data displays, and real-time feed processing.

```mermaid
graph TD
A[Landing Page '/' ] --> B[Framer Motion Intro]
A --> C[Dashboard '/dashboard']
C --> D[Webcam Feed Component]
C --> E[Chat-Style Output Panel]
C --> F[Settings / Logs Panel]
```

## 🛠️ Tech Stack
- **Next.js (App Router):** Server and Client-side abstractions.
- **Tailwind CSS:** Comprehensive utility-first styling system optimized for dark mode defaults and blue/purple gradients.
- **ShadCN UI:** Reusable component primitives (buttons, modals, sliders) styled for a sophisticated aesthetic.
- **Framer Motion:** Powerful physics-based animations for an immersive user introduction.

## 📁 Component Structure
- `app/page.tsx`: Contains the stunning visual introduction "Understanding the unseen language of expression".
- `app/dashboard/page.tsx`: The heart of the platform where raw inputs (webcam) and AI inferences happen in real-time.
- `components/ui`: ShadCN foundational pieces.
- `components/feed`: Connects direct browser media streams to the backend API `predict` endpoint.

## 🚀 Running Instructions
1. Install dependencies:
   ```bash
   npm install
   ```
2. Start the development server:
   ```bash
   npm run dev
   ```
3. Navigate to `http://localhost:3000` to see the application.
