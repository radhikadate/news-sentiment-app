# News Sentiment App - Frontend Design & Wireframes

## Document Information
- **Version**: 2.0 (Updated for Agentic)
- **Framework**: React
- **Target**: Modern browsers only
- **Responsive**: Desktop, tablet, mobile
- **Updates**: Single agent response (no polling)

---

## 1. Agentic Frontend Component Structure

```mermaid
graph TD
    A[App Root] --> B[DashboardComponent]
    
    B --> C[TopicInputComponent]
    B --> D[AgentReasoningComponent]
    B --> E[TwitterSentimentComponent]
    B --> F[NewsSentimentComponent]
    B --> G[ComparativeInsightsComponent]
    B --> H[ErrorHandlingComponent]
    
    C --> I[ValidationService]
    C --> J[AgentApiClient]
    
    D --> K["Agent Reasoning Display"]
    D --> L["Tools Used Display"]
    
    E --> M[ChartLibrary]
    F --> M
    G --> N["Insight Visualization"]
    
    H --> O["Agent Error Recovery"]
    
    style B fill:#e1f5fe
    style D fill:#f3e5f5
    style J fill:#fff3e0
```

## 2. Agentic User Flow

```mermaid
journey
    title User Journey - Agentic Sentiment Analysis
    section Input
      Enter topic: 5: User
      Set preferences: 4: User
      Click analyze: 5: User
    section Agent Execution
      Agent analyzes topic: 3: System
      Agent selects tools: 4: System
      Agent executes analysis: 4: System
      Agent synthesizes results: 5: System
    section Results
      View agent reasoning: 5: User
      Explore sentiment results: 5: User
      Read comparative insights: 4: User
      Understand agent decisions: 5: User
```

## 3. Layout Structure

### 3.1 Agentic Dashboard Layout
```
┌─────────────────────────────────────────────────────────────┐
│                        Header                                │
│  [Logo] AI Agent Sentiment Analysis  [Preferences]          │
├─────────────────────────────────────────────────────────────┤
│                    Topic Input                              │
│  [Enter news topic.....................] [Analyze w/ AI]   │
├─────────────────────────────────────────────────────────────┤
│                Agent Reasoning Panel                        │
│  🤖 How the AI Agent Analyzed This Topic:                  │
│  1. Identified as global environmental event               │
│  2. Selected Twitter + international news sources          │
│  3. Found 4 distinct sentiment themes                      │
│  [Tools Used: twitter_search, news_search, analyze_sent.]  │
├─────────────────────────────────────────────────────────────┤
│  Twitter Sentiment    │    News Sentiment                   │
│  (Agent Decision: ✓)  │    (Agent Decision: ✓)             │
│  ┌─────────────────┐  │  ┌─────────────────┐               │
│  │   Bar Chart     │  │  │ Multi-Country   │               │
│  │ + Agent Insights│  │  │   Bar Charts    │               │
│  └─────────────────┘  │  └─────────────────┘               │
├─────────────────────────────────────────────────────────────┤
│              Comparative Insights Panel                     │
│  🔍 Agent's Cross-Source Analysis:                         │
│  • Twitter more emotional, news more analytical            │
│  • Consensus on urgency, disagreement on solutions         │
│  • High confidence (91%) across all sources                │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 Agentic Mobile Layout (Stacked)
```
┌─────────────────────────┐
│        Header           │
├─────────────────────────┤
│     Topic Input         │
├─────────────────────────┤
│   Agent Reasoning       │
│   [Expandable Panel]    │
├─────────────────────────┤
│   Twitter Sentiment     │
│   ┌─────────────────┐   │
│   │ Chart + Agent   │   │
│   │    Insights     │   │
│   └─────────────────┘   │
├─────────────────────────┤
│   News Sentiment        │
│   ┌─────────────────┐   │
│   │ Multi-Country   │   │
│   │    Charts       │   │
│   └─────────────────┘   │
├─────────────────────────┤
│  Comparative Insights   │
│   ┌─────────────────┐   │
│   │ Agent Analysis  │   │
│   │   Summary       │   │
│   └─────────────────┘   │
└─────────────────────────┘
```

---

## 2. Component Wireframes

### 2.1 Topic Input Component
```
┌─────────────────────────────────────────────────────────────┐
│  Enter news topic to analyze sentiment                      │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ Climate change summit 2024                              ││
│  └─────────────────────────────────────────────────────────┘│
│                                           [Analyze Sentiment]│
│  ✓ Topic must be 1-500 characters                          │
└─────────────────────────────────────────────────────────────┘

Error State:
┌─────────────────────────────────────────────────────────────┐
│  Enter news topic to analyze sentiment                      │
│  ┌─────────────────────────────────────────────────────────┐│
│  │ @@##$$                                                  ││ (red border)
│  └─────────────────────────────────────────────────────────┘│
│  ❌ Please enter a valid news topic using letters and numbers│
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Progress Component
```
Loading State:
┌─────────────────────────────────────────────────────────────┐
│  Analysis Progress                                          │
│  ████████████████████░░░░░░░░░░ 65% Complete               │
│  📊 Analyzing Twitter sentiment...                         │
│  Estimated completion: 30 seconds                          │
└─────────────────────────────────────────────────────────────┘

Completed State:
┌─────────────────────────────────────────────────────────────┐
│  Analysis Complete ✓                                       │
│  ████████████████████████████████ 100% Complete           │
│  📈 All modules completed successfully                     │
└─────────────────────────────────────────────────────────────┘
```

### 2.3 Sentiment Chart Component
```
Twitter Sentiment Analysis:
┌─────────────────────────────────────────────────────────────┐
│  🐦 Twitter Sentiment Analysis                             │
│  Analyzed 850 out of 1000 tweets                          │
│                                                            │
│  Hopeful     ████████████████████ 35.2%                   │
│  Concerned   ██████████████ 28.7%                         │
│  Skeptical   ██████████ 20.1%                             │
│  Supportive  ████████ 16.0%                               │
│                                                            │
│  [Chart Type: Bar ▼] [Colors] [Filter]                    │
└─────────────────────────────────────────────────────────────┘

Error State:
┌─────────────────────────────────────────────────────────────┐
│  🐦 Twitter Sentiment Analysis                             │
│  ❌ Twitter analysis unavailable - rate limit reached      │
│  Other analysis modules will continue normally             │
│                                           [Retry Twitter]  │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Visual Design Specifications

### 3.1 Color Scheme
```css
/* Primary Colors */
--primary-blue: #2196F3
--primary-dark: #1976D2
--primary-light: #BBDEFB

/* Sentiment Colors (Customizable) */
--sentiment-positive: #4CAF50
--sentiment-negative: #F44336
--sentiment-neutral: #FF9800
--sentiment-mixed: #9C27B0

/* UI Colors */
--background: #FAFAFA
--surface: #FFFFFF
--text-primary: #212121
--text-secondary: #757575
--border: #E0E0E0
--error: #F44336
--success: #4CAF50
```

### 3.2 Typography
```css
/* Font Family */
font-family: 'Roboto', 'Helvetica Neue', Arial, sans-serif

/* Font Sizes */
--text-h1: 32px
--text-h2: 24px
--text-h3: 20px
--text-body: 16px
--text-caption: 14px
--text-small: 12px

/* Font Weights */
--weight-light: 300
--weight-regular: 400
--weight-medium: 500
--weight-bold: 700
```

### 3.3 Spacing System
```css
/* Spacing Scale */
--space-xs: 4px
--space-sm: 8px
--space-md: 16px
--space-lg: 24px
--space-xl: 32px
--space-xxl: 48px

/* Component Spacing */
--component-padding: var(--space-md)
--section-margin: var(--space-lg)
--grid-gap: var(--space-md)
```

---

## 4. Responsive Breakpoints

### 4.1 Breakpoint Definitions
```css
/* Mobile First Approach */
--mobile: 320px
--tablet: 768px
--desktop: 1024px
--large: 1440px

@media (max-width: 767px) { /* Mobile */ }
@media (min-width: 768px) and (max-width: 1023px) { /* Tablet */ }
@media (min-width: 1024px) { /* Desktop */ }
```

### 4.2 Layout Adaptations
- **Desktop**: 2x2 grid for sentiment charts
- **Tablet**: 2x2 grid with smaller charts
- **Mobile**: Single column stack layout

---

## 5. Interactive States

### 5.1 Button States
```css
/* Primary Button */
.btn-primary {
  background: var(--primary-blue);
  color: white;
  padding: 12px 24px;
  border-radius: 4px;
}

.btn-primary:hover {
  background: var(--primary-dark);
}

.btn-primary:disabled {
  background: #CCCCCC;
  cursor: not-allowed;
}
```

### 5.2 Loading States
- Skeleton loading for charts
- Progress bars for analysis
- Spinner for button actions
- Shimmer effect for content loading

### 5.3 Error States
- Red border for invalid inputs
- Error icons and messages
- Retry buttons for failed modules
- Toast notifications for system errors

---

## 6. Chart Customization Interface

### 6.1 Chart Type Selector
```
┌─────────────────────────────────────────────────────────────┐
│  Chart Display Options                                      │
│  Type: [Bar Chart ▼] [Pie Chart] [Line Chart]             │
│  Colors: [Default ▼] [Custom] [High Contrast]             │
│  Filter: [☑ High Confidence Only] [☐ Show Uncertain]      │
└─────────────────────────────────────────────────────────────┘
```

### 6.2 Color Customization
```
┌─────────────────────────────────────────────────────────────┐
│  Customize Sentiment Colors                                 │
│  Hopeful:    [████] #4CAF50  [Color Picker]               │
│  Concerned:  [████] #FF9800  [Color Picker]               │
│  Skeptical:  [████] #F44336  [Color Picker]               │
│  Supportive: [████] #2196F3  [Color Picker]               │
│                                    [Reset] [Apply Changes] │
└─────────────────────────────────────────────────────────────┘
```

---

## 7. User Flow Wireframes

### 7.1 Initial Load
```
Step 1: Landing Page
┌─────────────────────────────────────────────────────────────┐
│  News Sentiment Analysis                                    │
│  Analyze public sentiment across Twitter and news sources  │
│                                                            │
│  [Enter news topic.....................] [Analyze]        │
│                                                            │
│  📊 Get insights from multiple sources                     │
│  🌍 Compare global perspectives                            │
│  📈 Real-time sentiment analysis                          │
└─────────────────────────────────────────────────────────────┘
```

### 7.2 Analysis in Progress
```
Step 2: Analysis Running
┌─────────────────────────────────────────────────────────────┐
│  Analyzing: "Climate change summit 2024"                   │
│  ████████████████████░░░░░░░░░░ 65% Complete               │
│                                                            │
│  ✓ Twitter Analysis    │  ⏳ Domestic News                 │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Results Ready   │   │  │ Analyzing...    │              │
│  └─────────────────┘   │  └─────────────────┘              │
│                        │                                   │
│  ⏳ International News │  ⏳ Your Country News              │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Extracting...   │   │  │ Pending...      │              │
│  └─────────────────┘   │  └─────────────────┘              │
└─────────────────────────────────────────────────────────────┘
```

### 7.3 Complete Results
```
Step 3: Analysis Complete
┌─────────────────────────────────────────────────────────────┐
│  Results for: "Climate change summit 2024"                 │
│  Analysis completed in 45 seconds                          │
│                                                            │
│  Twitter (850 tweets)  │  Domestic News (8 sources)       │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Hopeful    35%  │   │  │ Optimistic 62%  │              │
│  │ Concerned  29%  │   │  │ Skeptical  38%  │              │
│  │ Skeptical  20%  │   │  │                 │              │
│  │ Support.   16%  │   │  │                 │              │
│  └─────────────────┘   │  └─────────────────┘              │
│                        │                                   │
│  International (7)     │  Your Country (9)                │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Supportive 71%  │   │  │ Balanced   56%  │              │
│  │ Critical   29%  │   │  │ Concerned  44%  │              │
│  └─────────────────┘   │  └─────────────────┘              │
│                                                            │
│  [New Analysis] [Customize View] [Share Results]           │
└─────────────────────────────────────────────────────────────┘
```

---

## 8. Error Handling Wireframes

### 8.1 Partial Failure
```
┌─────────────────────────────────────────────────────────────┐
│  Results for: "Climate change summit 2024"                 │
│  ⚠️ Partial results - some sources unavailable             │
│                                                            │
│  Twitter (850 tweets)  │  Domestic News (3 sources)       │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Results Ready   │   │  │ Limited Results │              │
│  └─────────────────┘   │  └─────────────────┘              │
│                        │  ⚠️ 7 sources unavailable         │
│                        │  [Retry Domestic News]            │
│  ❌ International News │  Your Country (9)                │
│  ┌─────────────────┐   │  ┌─────────────────┐              │
│  │ Analysis Failed │   │  │ Results Ready   │              │
│  │ [Retry]         │   │  │                 │              │
│  └─────────────────┘   │  └─────────────────┘              │
└─────────────────────────────────────────────────────────────┘
```

### 8.2 Complete Failure
```
┌─────────────────────────────────────────────────────────────┐
│  Analysis Failed                                           │
│  ❌ Unable to analyze "Invalid topic @@##"                │
│                                                            │
│  Please check your input and try again:                   │
│  • Topic must contain valid characters                    │
│  • Use letters, numbers, and basic punctuation           │
│  • Topic should be 1-500 characters long                 │
│                                                            │
│  [Try Different Topic] [Contact Support]                  │
└─────────────────────────────────────────────────────────────┘
```

---

## 9. Accessibility Features

### 9.1 Keyboard Navigation
- Tab order: Topic input → Analyze button → Chart controls → Retry buttons
- Enter key activates buttons
- Arrow keys navigate chart data
- Escape key closes modals/dropdowns

### 9.2 Screen Reader Support
```html
<!-- ARIA Labels -->
<input aria-label="Enter news topic for sentiment analysis" />
<button aria-describedby="analyze-help">Analyze Sentiment</button>
<div id="analyze-help">Starts analysis across Twitter and news sources</div>

<!-- Chart Accessibility -->
<div role="img" aria-label="Twitter sentiment: 35% Hopeful, 29% Concerned">
  <!-- Chart content -->
</div>
```

### 9.3 Visual Accessibility
- High contrast mode support
- Minimum 4.5:1 color contrast ratio
- Focus indicators on all interactive elements
- Text alternatives for all visual content

---

## 10. Animation and Transitions

### 10.1 Loading Animations
```css
/* Progress bar animation */
.progress-bar {
  transition: width 0.3s ease-in-out;
}

/* Chart loading skeleton */
.chart-skeleton {
  animation: shimmer 1.5s infinite;
}

@keyframes shimmer {
  0% { background-position: -200px 0; }
  100% { background-position: calc(200px + 100%) 0; }
}
```

### 10.2 State Transitions
- Smooth transitions between loading/complete states
- Fade-in animations for new content
- Slide animations for mobile navigation
- Bounce effect for error states

---

**Frontend Design Status**: Complete with wireframes and specifications  
**Implementation Ready**: All components designed for React development