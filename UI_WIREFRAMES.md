# InnovaLens - UI Wireframes & Component Structure

## Design System

### Color Palette (Dark Mode - Default)

**Primary Colors**
- Primary: `#6366f1` (Indigo 500)
- Primary Hover: `#4f46e5` (Indigo 600)
- Primary Light: `#818cf8` (Indigo 400)

**Secondary Colors**
- Secondary: `#10b981` (Emerald 500)
- Accent: `#f59e0b` (Amber 500)
- Danger: `#ef4444` (Red 500)

**Background Colors**
- Background: `#0f172a` (Slate 900)
- Surface: `#1e293b` (Slate 800)
- Surface Light: `#334155` (Slate 700)
- Card: `rgba(30, 41, 59, 0.8)` (Glassmorphism)

**Text Colors**
- Text Primary: `#f8fafc` (Slate 50)
- Text Secondary: `#cbd5e1` (Slate 300)
- Text Muted: `#64748b` (Slate 500)

**Borders**
- Border: `#334155` (Slate 700)
- Border Light: `#475569` (Slate 600)

### Typography

**Font Family**
- Primary: Inter (Google Fonts)
- Monospace: JetBrains Mono (for code)

**Font Sizes**
- Heading 1: 36px (H1)
- Heading 2: 30px (H2)
- Heading 3: 24px (H3)
- Heading 4: 20px (H4)
- Body Large: 16px
- Body: 14px
- Small: 12px

**Font Weights**
- Regular: 400
- Medium: 500
- Semibold: 600
- Bold: 700

### Spacing Scale

- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px
- 3xl: 64px

### Border Radius

- sm: 4px
- md: 8px
- lg: 12px
- xl: 16px
- full: 9999px

### Shadows

- sm: `0 1px 2px 0 rgba(0, 0, 0, 0.05)`
- md: `0 4px 6px -1px rgba(0, 0, 0, 0.1)`
- lg: `0 10px 15px -3px rgba(0, 0, 0, 0.1)`
- xl: `0 20px 25px -5px rgba(0, 0, 0, 0.1)`
- glow: `0 0 20px rgba(99, 102, 241, 0.3)`

### Glassmorphism Effect

```css
background: rgba(30, 41, 59, 0.8);
backdrop-filter: blur(12px);
border: 1px solid rgba(255, 255, 255, 0.1);
```

---

## Page Layouts

### 1. Landing Page (`/`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Header: Logo | Features | Pricing | About | Login Button    │
├─────────────────────────────────────────────────────────────┤
│  Hero Section                                                  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Headline: "Transform Ideas into Innovation"          │  │
│  │  Subhead: "AI-powered innovation intelligence platform" │  │
│  │  CTA Buttons: "Get Started" | "Learn More"             │  │
│  │  Animated illustration/graphic                         │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
│  Features Section (3 columns)                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Icon        │  │  Icon        │  │  Icon        │      │
│  │  Patent      │  │  Product     │  │  AI          │      │
│  │  Search      │  │  Search      │  │  Analysis    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                                                               │
│  How It Works Section (Steps)                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Step 1 → Step 2 → Step 3 → Step 4                    │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
│  Testimonials Carousel                                        │
│                                                               │
│  CTA Section                                                  │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  "Ready to innovate?" | "Start Free Trial"           │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
│  Footer                                                       │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Links | Social | Copyright                          │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Header`
- `HeroSection`
- `FeatureCard`
- `HowItWorks`
- `TestimonialCarousel`
- `CTASection`
- `Footer`

---

### 2. Login Page (`/login`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Header: Logo | "Don't have an account? Sign up"             │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Login Form (Centered Card)                             │  │
│  │  ┌─────────────────────────────────────────────────┐  │  │
│  │  │  Logo                                            │  │  │
│  │  │  Heading: "Welcome back"                         │  │  │
│  │  │                                                   │  │  │
│  │  │  Email Input                                     │  │  │
│  │  │  Password Input                                  │  │  │
│  │  │  "Forgot password?" link                         │  │  │
│  │  │                                                   │  │  │
│  │  │  [Login Button]                                  │  │  │
│  │  │                                                   │  │  │
│  │  │  Divider: "OR"                                   │  │  │
│  │  │                                                   │  │  │
│  │  │  [Continue with Google]                          │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `AuthHeader`
- `LoginForm`
- `GoogleLoginButton`
- `Divider`

---

### 3. Signup Page (`/signup`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Header: Logo | "Already have an account? Login"             │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Signup Form (Centered Card)                            │  │
│  │  ┌─────────────────────────────────────────────────┐  │  │
│  │  │  Logo                                            │  │  │
│  │  │  Heading: "Create your account"                 │  │  │
│  │  │                                                   │  │  │
│  │  │  Full Name Input                                 │  │  │
│  │  │  Email Input                                     │  │  │
│  │  │  Password Input                                  │  │  │
│  │  │  Confirm Password Input                          │  │  │
│  │  │  Terms checkbox                                  │  │  │
│  │  │                                                   │  │  │
│  │  │  [Create Account Button]                          │  │  │
│  │  │                                                   │  │  │
│  │  │  Divider: "OR"                                   │  │  │
│  │  │                                                   │  │  │
│  │  │  [Continue with Google]                          │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `AuthHeader`
- `SignupForm`
- `GoogleLoginButton`
- `Divider`

---

### 4. Dashboard (`/dashboard`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Left)                                               │
│  ┌──────────────────┐                                        │
│  │  Logo            │                                        │
│  ├──────────────────┤                                        │
│  │  Dashboard       │  ← Active                             │
│  │  Ideas           │                                        │
│  │  Reports         │                                        │
│  │  Search          │                                        │
│  │  Bookmarks       │                                        │
│  │  Compare         │                                        │
│  │  Settings        │                                        │
│  ├──────────────────┤                                        │
│  │  Logout          │                                        │
│  └──────────────────┘                                        │
│                                                               │
│  Main Content (Right)                                         │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Dashboard" | User Avatar | Notifications      │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Stats Cards Row (4 cards)                               │  │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐      │  │
│  │  │ Total   │ │ Reports │ │ Avg     │ │ This    │      │  │
│  │  │ Ideas   │ │         │ │ Score   │ │ Month   │      │  │
│  │  │   15    │ │   12    │ │  75.5   │ │   3     │      │  │
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘      │  │
│  │                                                           │  │
│  │  Charts Row (2 columns)                                   │  │
│  │  ┌─────────────────────┐ ┌─────────────────────┐       │  │
│  │  │  Innovation Score    │ │  Ideas by Category  │       │  │
│  │  │  History (Line Chart)│ │  (Donut Chart)      │       │  │
│  │  └─────────────────────┘ └─────────────────────┘       │  │
│  │                                                           │  │
│  │  Recent Ideas Section                                      │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  "Recent Ideas" | [View All]                    │   │  │
│  │  │                                                   │   │  │
│  │  │  ┌──────────────┐ ┌──────────────┐              │   │  │
│  │  │  │ Idea Card 1  │ │ Idea Card 2  │              │   │  │
│  │  │  └──────────────┘ └──────────────┘              │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Activity Feed                                             │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  "Recent Activity"                                │   │  │
│  │  │  • Created "Smart Water Bottle" - 2 hours ago    │   │  │
│  │  │  • Generated report for "AI Assistant" - 1 day   │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `DashboardHeader`
- `StatsCard`
- `ChartContainer`
- `IdeaCard`
- `ActivityFeed`

---

### 5. Ideas List Page (`/ideas`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Ideas" | [New Idea Button]                   │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Filters Row                                              │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐   │  │
│  │  │ Search Input │ │ Category     │ │ Status       │   │  │
│  │  │              │ │ Dropdown     │ │ Dropdown     │   │  │
│  │  └──────────────┘ └──────────────┘ └──────────────┘   │  │
│  │                                                           │  │
│  │  Ideas Grid (Responsive)                                  │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐   │  │
│  │  │ Idea Card 1  │ │ Idea Card 2  │ │ Idea Card 3  │   │  │
│  │  │ Title        │ │ Title        │ │ Title        │   │  │
│  │  │ Category     │ │ Category     │ │ Category     │   │  │
│  │  │ Score: 78    │ │ Score: 85    │ │ Score: 72    │   │  │
│  │  │ Status       │ │ Status       │ │ Status       │   │  │
│  │  └──────────────┘ └──────────────┘ └──────────────┘   │  │
│  │                                                           │  │
│  │  Pagination                                               │  │
│  │  [← Prev] [1] [2] [3] ... [10] [Next →]                 │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `FilterBar`
- `IdeaCard`
- `Pagination`

---

### 6. New Idea Page (`/ideas/new`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "New Idea" | [Save Draft] | [Analyze]         │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Idea Form (Two Columns)                                  │  │
│  │  ┌─────────────────────┬─────────────────────────┐    │  │
│  │  │                     │                         │    │  │
│  │  │ Title Input          │  Category Dropdown      │    │  │
│  │  │                     │                         │    │  │
│  │  │ Description         │  File Upload Area       │    │  │
│  │  │ (Rich Text Editor)   │  ┌───────────────────┐  │    │  │
│  │  │                     │  │  Drag & Drop      │  │    │  │
│  │  │                     │  │  or Click to      │  │    │  │
│  │  │                     │  │  Upload           │  │    │  │
│  │  │                     │  └───────────────────┘  │    │  │
│  │  │                     │                         │    │  │
│  │  │                     │  Uploaded Files List   │    │  │
│  │  │                     │  • document.pdf        │    │  │
│  │  │                     │  • sketch.png          │    │  │
│  │  │                     │                         │    │  │
│  │  └─────────────────────┴─────────────────────────┘    │  │
│  │                                                           │  │
│  │  Tips Section                                             │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  💡 Tips for a great idea description:            │   │  │
│  │  │  • Describe the problem you're solving           │   │  │
│  │  │  • Explain how your solution works               │   │  │
│  │  │  • Mention target users and use cases             │   │  │
│  │  │  • Include technical details if applicable         │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `IdeaForm`
- `RichTextEditor`
- `FileUploader`
- `FileList`
- `TipsCard`

---

### 7. Idea Detail Page (`/ideas/[id]`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Smart Water Bottle" | [Edit] | [Delete]       │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Idea Overview Card                                       │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Title: Smart Water Bottle                        │   │  │
│  │  │  Category: Healthcare                             │   │  │
│  │  │  Status: Completed ✓                              │   │  │
│  │  │  Innovation Score: 78.5/100                       │   │  │
│  │  │                                                   │   │  │
│  │  │  Description:                                     │   │  │
│  │  │  A smart water bottle that monitors hydration... │   │  │
│  │  │                                                   │   │  │
│  │  │  Files: [View 2 files]                            │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Innovation Score Breakdown                               │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  ┌────────────┐ ┌────────────┐ ┌────────────┐  │   │  │
│  │  │  │ Novelty    │ │ Market     │ │ Feature    │  │   │  │
│  │  │  │   85%      │ │ Uniqueness │ │ Overlap    │  │   │  │
│  │  │  │   ██████   │ │   72%      │ │   65%      │  │   │  │
│  │  │  └────────────┘ └────────────┘ └────────────┘  │   │  │
│  │  │                                                   │   │  │
│  │  │  ┌────────────┐ ┌────────────┐ ┌────────────┐  │   │  │
│  │  │  │ Tech       │ │ Complexity │ │ Impact     │  │   │  │
│  │  │  │ Overlap    │ │            │ │            │  │   │  │
│  │  │  │   70%      │ │   80%      │ │   90%      │  │   │  │
│  │  │  └────────────┘ └────────────┘ └────────────┘  │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Tabs: [Report] [Similar Patents] [Similar Products]     │  │
│  │                                                           │  │
│  │  Tab Content: Report                                      │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Executive Summary                                │   │  │
│  │  │  This idea presents a novel approach to...       │   │  │
│  │  │                                                   │   │  │
│  │  │  Market Gaps                                       │   │  │
│  │  │  • Missing solutions: Elderly hydration...      │   │  │
│  │  │                                                   │   │  │
│  │  │  Technology Recommendations                         │   │  │
│  │  │  • Programming: Python, JavaScript                │   │  │
│  │  │                                                   │   │  │
│  │  │  AI Suggestions                                    │   │  │
│  │  │  • New features: Medication tracking             │   │  │
│  │  │                                                   │   │  │
│  │  │  [Download PDF Report] [Regenerate Report]        │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `IdeaOverviewCard`
- `ScoreBreakdown`
- `Tabs`
- `ReportContent`
- `DownloadButton`

---

### 8. Reports List Page (`/reports`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Reports" | [Export All]                     │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Filters Row                                              │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐   │  │
│  │  │ Search Input │ │ Date Range   │ │ Idea Filter  │   │  │
│  │  └──────────────┘ └──────────────┘ └──────────────┘   │  │
│  │                                                           │  │
│  │  Reports Table                                            │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Title            │ Idea      │ Score │ Date      │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ Smart Water      │ Smart     │ 78.5  │ Jan 15    │   │  │
│  │  │ Bottle Report    │ Water     │       │           │   │  │
│  │  │                  │ Bottle    │       │           │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ AI Assistant     │ AI        │ 85.0  │ Jan 10    │   │  │
│  │  │ Report           │ Assistant │       │           │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ ...                                             │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Pagination                                               │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `FilterBar`
- `ReportsTable`
- `Pagination`

---

### 9. Patent Search Page (`/search/patents`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Patent Search"                                 │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Search Bar (Large)                                       │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ 🔍 Search patents...                            │   │  │
│  │  │ [Search Button]                                  │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Advanced Filters (Collapsible)                          │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Status: [Dropdown] | Owner: [Input]              │   │  │
│  │  │ Year: [From] - [To] | Min Similarity: [Slider]   │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Results: 156 patents found                               │  │
│  │                                                           │  │
│  │  Patent Cards List                                        │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Patent Card 1                                     │   │  │
│  │  │ ┌─────────────────────────────────────────────┐ │   │  │
│  │  │ │ US1234567 - Hydration Monitoring Device     │ │   │  │
│  │  │ │ Owner: Tech Corp | Status: Granted         │ │   │  │
│  │  │ │ Similarity: 82.5% ████████░░                 │ │   │  │
│  │  │ │ Abstract: A device for monitoring...         │ │   │  │
│  │  │ │ [View Details] [Bookmark] [Compare]          │ │   │  │
│  │  │ └─────────────────────────────────────────────┘ │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ Patent Card 2                                     │   │  │
│  │  │ ...                                             │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Pagination                                               │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `SearchBar`
- `AdvancedFilters`
- `PatentCard`
- `Pagination`

---

### 10. Product Search Page (`/search/products`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Product Search"                                │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Search Bar (Large)                                       │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ 🔍 Search products...                            │   │  │
│  │  │ [Search Button]                                  │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Advanced Filters (Collapsible)                          │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Category: [Dropdown] | Company: [Input]          │   │  │
│  │  │ Year: [From] - [To] | Min Similarity: [Slider]   │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Results: 45 products found                               │  │
│  │                                                           │  │
│  │  Product Cards List                                       │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Product Card 1                                    │   │  │
│  │  │ ┌─────────────────────────────────────────────┐ │   │  │
│  │  │ │ HidrateSpark by Hidrate                      │ │   │  │
│  │  │ │ Category: Healthcare | Year: 2018           │ │   │  │
│  │  │ │ Similarity: 75.0% ███████░░░                 │ │   │  │
│  │  │ │ Features: LED reminders, app sync...          │ │   │  │
│  │  │ │ Price: $49.99 | [Visit Website]              │ │   │  │
│  │  │ │ [View Details] [Bookmark] [Compare]          │ │   │  │
│  │  │ └─────────────────────────────────────────────┘ │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ Product Card 2                                    │   │  │
│  │  │ ...                                             │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Pagination                                               │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `SearchBar`
- `AdvancedFilters`
- `ProductCard`
- `Pagination`

---

### 11. Bookmarks Page (`/bookmarks`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Bookmarks"                                     │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Tabs: [All] [Patents] [Products]                        │  │
│  │                                                           │  │
│  │  Bookmarks Grid                                           │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐   │  │
│  │  │ Patent Card  │ │ Product Card │ │ Patent Card  │   │  │
│  │  │ (Bookmarked) │ │ (Bookmarked) │ │ (Bookmarked) │   │  │
│  │  └──────────────┘ └──────────────┘ └──────────────┘   │  │
│  │                                                           │  │
│  │  Empty State (if no bookmarks)                            │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  📚 No bookmarks yet                            │   │  │
│  │  │  Start searching and bookmark items you like     │   │  │
│  │  │  [Go to Search]                                  │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `Tabs`
- `PatentCard`
- `ProductCard`
- `EmptyState`

---

### 12. Compare Ideas Page (`/compare`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Compare Ideas"                                 │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Idea Selection                                            │  │
│  │  ┌─────────────────────┬─────────────────────────┐    │  │
│  │  │ Select Idea 1        │  Select Idea 2          │    │  │
│  │  │ [Dropdown]           │  [Dropdown]             │    │  │
│  │  └─────────────────────┴─────────────────────────┘    │  │
│  │                                                           │  │
│  │  Comparison View                                          │  │
│  │  ┌─────────────────────┬─────────────────────────┐    │  │
│  │  │                     │                         │    │  │
│  │  │ Idea 1              │  Idea 2                 │    │  │
│  │  │ Smart Water Bottle  │  Hydration Watch        │    │  │
│  │  │                     │                         │    │  │
│  │  │ Innovation Score    │  Innovation Score        │    │  │
│  │  │ 78.5                │  72.0                    │    │  │
│  │  │ ████████░░          │  ███████░░░              │    │  │
│  │  │                     │                         │    │  │
│  │  │ Novelty: 85%        │  Novelty: 78%           │    │  │
│  │  │ Market: 72%         │  Market: 68%            │    │  │
│  │  │ Tech: 70%           │  Tech: 75%              │    │  │
│  │  │                     │                         │    │  │
│  │  └─────────────────────┴─────────────────────────┘    │  │
│  │                                                           │  │
│  │  Similarity Analysis                                      │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Overall Similarity: 65.0%                       │   │  │
│  │  │  ████████░░░░                                     │   │  │
│  │  │                                                   │   │  │
│  │  │  Key Differences:                                 │   │  │
│  │  │  • Idea 1 has higher novelty score (+7%)         │   │  │
│  │  │  • Idea 2 uses different technology approach     │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `IdeaSelector`
- `ComparisonCard`
- `SimilarityAnalysis`

---

### 13. Settings Page (`/settings`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (Same as Dashboard)                                 │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Settings"                                       │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  Settings Tabs: [Profile] [Security] [Notifications]      │  │
│  │                                                           │  │
│  │  Profile Tab                                               │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Avatar Upload                                    │   │  │
│  │  │  ┌──────────┐  [Change Avatar]                   │   │  │
│  │  │  │  Avatar  │                                    │   │  │
│  │  │  └──────────┘                                    │   │  │
│  │  │                                                   │   │  │
│  │  │  Full Name: [Input]                               │   │  │
│  │  │  Email: user@example.com (read-only)             │   │  │
│  │  │                                                   │   │  │
│  │  │  [Save Changes]                                   │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Security Tab                                             │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Change Password                                  │   │  │
│  │  │  Current Password: [Input]                        │   │  │
│  │  │  New Password: [Input]                           │   │  │
│  │  │  Confirm Password: [Input]                        │   │  │
│  │  │                                                   │   │  │
│  │  │  [Update Password]                               │   │  │
│  │  │                                                   │   │  │
│  │  │  Connected Accounts                               │   │  │
│  │  │  ✓ Google (connected) [Disconnect]               │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  Notifications Tab                                        │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │  Email Notifications                              │   │  │
│  │  │  [ ] Report ready                                 │   │  │
│  │  │  [x] Analysis completed                          │   │  │
│  │  │                                                   │   │  │
│  │  │  Push Notifications                               │   │  │
│  │  │  [x] New features                                 │   │  │
│  │  │  [ ] System updates                               │   │  │
│  │  │                                                   │   │  │
│  │  │  [Save Preferences]                              │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `Sidebar`
- `PageHeader`
- `Tabs`
- `AvatarUpload`
- `SettingsForm`
- `ToggleSwitch`

---

### 14. Admin Dashboard (`/admin`)

**Layout Structure**
```
┌─────────────────────────────────────────────────────────────┐
│  Admin Sidebar (Left)                                         │
│  ┌──────────────────┐                                        │
│  │  Admin Logo      │                                        │
│  ├──────────────────┤                                        │
│  │  Dashboard       │  ← Active                             │
│  │  Users           │                                        │
│  │  Reports         │                                        │
│  │  Patents         │                                        │
│  │  Products        │                                        │
│  │  Analytics       │                                        │
│  │  Logs            │                                        │
│  │  Feedback        │                                        │
│  │  Settings        │                                        │
│  ├──────────────────┤                                        │
│  │  Back to App     │                                        │
│  └──────────────────┘                                        │
│                                                               │
│  Main Content                                                 │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  Header: "Admin Dashboard" | System Status: 🟢 Healthy   │  │
│  ├───────────────────────────────────────────────────────┤  │
│  │                                                           │  │
│  │  System Stats Cards (6 cards)                             │  │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐       │  │
│  │  │ Total   │ │ Active  │ │ Total   │ │ Patents │       │  │
│  │  │ Users   │ │ Users   │ │ Ideas   │ │         │       │  │
│  │  │  1,500  │ │  1,200  │ │  5,000  │ │ 10,000  │       │  │
│  │  └─────────┘ └─────────┘ └─────────┘ └─────────┘       │  │
│  │  ┌─────────┐ ┌─────────┐                                 │  │
│  │  │ Products│ │ Searches│                                 │  │
│  │  │  5,000  │ │ 50,000  │                                 │  │
│  │  └─────────┘ └─────────┘                                 │  │
│  │                                                           │  │
│  │  Charts Row (2 columns)                                   │  │
│  │  ┌─────────────────────┐ ┌─────────────────────┐       │  │
│  │  │  User Growth        │ │  Report Generation  │       │  │
│  │  │  (Line Chart)       │ │  Trend (Bar Chart)  │       │  │
│  │  └─────────────────────┘ └─────────────────────┘       │  │
│  │                                                           │  │
│  │  Recent Activity Table                                    │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ User          | Action       | Time              │   │  │
│  │  ├─────────────────────────────────────────────────┤   │  │
│  │  │ john@...      | Login        | 2 min ago         │   │  │
│  │  │ jane@...      | Created idea | 5 min ago         │   │  │
│  │  │ ...                                             │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  │  System Health                                            │  │
│  │  ┌─────────────────────────────────────────────────┐   │  │
│  │  │ Database: 🟢 Healthy | Redis: 🟢 Healthy        │   │  │
│  │  │ ChromaDB: 🟢 Healthy | OpenAI: 🟢 Connected     │   │  │
│  │  └─────────────────────────────────────────────────┘   │  │
│  │                                                           │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Components Used**
- `AdminSidebar`
- `AdminHeader`
- `StatsCard`
- `ChartContainer`
- `ActivityTable`
- `SystemHealth`

---

## Component Specifications

### 1. Button Component

**Variants:**
- Primary (filled)
- Secondary (outline)
- Ghost (transparent)
- Danger (red)
- Success (green)

**Sizes:**
- sm (small)
- md (medium)
- lg (large)

**States:**
- Default
- Hover
- Active
- Disabled
- Loading

### 2. Card Component

**Variants:**
- Default
- Elevated
- Glassmorphism

**Props:**
- Title
- Subtitle
- Actions
- Footer

### 3. Input Component

**Types:**
- Text
- Email
- Password
- Number
- Textarea
- Search

**States:**
- Default
- Focus
- Error
- Disabled

### 4. Badge Component

**Variants:**
- Default
- Success
- Warning
- Danger
- Info

### 5. Progress Bar Component

**Variants:**
- Linear
- Circular

**Features:**
- Animated
- With label
- With percentage

### 6. Table Component

**Features:**
- Sortable columns
- Filterable rows
- Selectable rows
- Pagination
- Row actions

### 7. Dialog/Modal Component

**Types:**
- Alert
- Confirm
- Form
- Custom content

**Features:**
- Backdrop blur
- Animation
- Close on escape
- Close on backdrop click

### 8. Dropdown Menu Component

**Features:**
- Keyboard navigation
- Submenus
- Icons
- Dividers

### 9. Tabs Component

**Variants:**
- Underline
- Pill
- Card

### 10. Toast/Notification Component

**Types:**
- Success
- Error
- Warning
- Info

**Features:**
- Auto-dismiss
- Manual dismiss
- Action button
- Progress bar

### 11. Skeleton Component

**Types:**
- Text
- Card
- Avatar
- Table row

### 12. Avatar Component

**Variants:**
- Image
- Initials
- Icon

**Sizes:**
- xs, sm, md, lg, xl

### 13. Chart Components

**Types:**
- Line chart
- Bar chart
- Donut chart
- Pie chart
- Area chart

**Features:**
- Responsive
- Tooltips
- Legend
- Animation

---

## Responsive Breakpoints

- **Mobile**: < 640px (sm)
- **Tablet**: 640px - 1024px (md)
- **Desktop**: 1024px - 1280px (lg)
- **Large Desktop**: > 1280px (xl)

---

## Animation Specifications

### Page Transitions
- Fade in: 300ms
- Slide up: 400ms

### Component Animations
- Button hover: 150ms
- Card hover: 200ms
- Modal open: 300ms
- Toast slide: 400ms

### Loading States
- Skeleton pulse: 1.5s
- Spinner: 1s

---

## Accessibility

- ARIA labels for all interactive elements
- Keyboard navigation support
- Focus indicators
- Screen reader support
- Color contrast compliance (WCAG AA)
- Skip to main content link

---

## Dark Mode Implementation

- Default to dark mode
- System preference detection
- Manual toggle in settings
- Persistent preference storage
- Smooth transitions between modes
