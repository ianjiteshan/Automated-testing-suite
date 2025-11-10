# Automated Web Testing Suite - Complete Project Structure

## 📦 Archive Contents

**File**: `automated-testing-suite-complete.tar.gz`  
**Size**: 487 KB  
**Format**: Compressed tar archive  
**Exclusions**: node_modules, venv, .next, dist, build, __pycache__, .pytest_cache, *.pyc

## 📁 Directory Structure

```
automated-testing-suite/
│
├── 📄 Project Root Files
│   ├── Jenkinsfile                 # Jenkins CI/CD pipeline configuration
│   ├── TESTING_GUIDE.md            # Comprehensive testing setup guide (600+ lines)
│   ├── PROJECT_SUMMARY.md          # Project overview and deliverables
│   ├── todo.md                     # Project tracking and status
│   ├── package.json                # Node.js dependencies
│   ├── pnpm-lock.yaml              # Dependency lock file
│   ├── drizzle.config.ts           # Database ORM configuration
│   ├── components.json             # shadcn/ui configuration
│   ├── tsconfig.json               # TypeScript configuration
│   ├── vite.config.ts              # Vite build configuration
│   ├── .prettierrc                 # Code formatting rules
│   ├── .prettierignore             # Prettier ignore patterns
│   └── .gitignore                  # Git ignore patterns
│
├── 📂 client/                      # React Frontend Application
│   ├── index.html                  # HTML entry point
│   ├── vite-env.d.ts               # Vite environment types
│   ├── public/                     # Static assets
│   │   └── .gitkeep
│   └── src/
│       ├── main.tsx                # React entry point
│       ├── App.tsx                 # Main app component with routing
│       ├── index.css               # Global styles and theme variables
│       ├── const.ts                # Application constants (APP_TITLE, APP_LOGO)
│       ├── _core/
│       │   └── hooks/
│       │       └── useAuth.ts       # Authentication hook
│       ├── components/
│       │   ├── ErrorBoundary.tsx   # Error boundary component
│       │   ├── DashboardLayout.tsx # Dashboard layout (sidebar + content)
│       │   ├── DashboardLayoutSkeleton.tsx # Loading skeleton
│       │   ├── AIChatBox.tsx       # AI chat interface
│       │   ├── Map.tsx             # Google Maps integration
│       │   ├── ManusDialog.tsx      # Custom dialog component
│       │   └── ui/                 # shadcn/ui components (60+ components)
│       │       ├── button.tsx
│       │       ├── card.tsx
│       │       ├── dialog.tsx
│       │       ├── input.tsx
│       │       ├── table.tsx
│       │       ├── tabs.tsx
│       │       ├── form.tsx
│       │       ├── select.tsx
│       │       └── ... (50+ more UI components)
│       ├── contexts/
│       │   └── ThemeContext.tsx    # Theme provider (light/dark mode)
│       ├── hooks/
│       │   ├── useComposition.ts   # Composition hook
│       │   ├── useMobile.tsx       # Mobile detection hook
│       │   └── usePersistFn.ts     # Persistent function hook
│       ├── lib/
│       │   ├── trpc.ts             # tRPC client configuration
│       │   └── utils.ts            # Utility functions
│       └── pages/
│           ├── Home.tsx            # Home page component
│           ├── NotFound.tsx        # 404 page
│           └── ComponentShowcase.tsx # Component showcase page
│
├── 📂 server/                      # Express Backend Application
│   ├── routers.ts                  # tRPC procedure definitions
│   │   ├── auth.me                 # Get current user
│   │   ├── auth.logout             # Logout user
│   │   ├── products.list           # Get products with pagination
│   │   ├── products.categories     # Get all categories
│   │   ├── products.byId           # Get product details
│   │   ├── products.byCategory     # Filter by category
│   │   ├── cart.list               # Get user's cart
│   │   ├── cart.add                # Add to cart
│   │   ├── cart.update             # Update quantity
│   │   ├── cart.remove             # Remove from cart
│   │   ├── cart.clear              # Clear cart
│   │   ├── orders.list             # Get user's orders
│   │   ├── orders.byId             # Get order details
│   │   ├── orders.create           # Create order
│   │   ├── reviews.byProduct       # Get reviews
│   │   └── reviews.add             # Add review
│   ├── db.ts                       # Database query helpers
│   │   ├── getCategories()
│   │   ├── getProducts()
│   │   ├── getProductById()
│   │   ├── getProductsByCategory()
│   │   ├── getCartItems()
│   │   ├── addToCart()
│   │   ├── updateCartItem()
│   │   ├── removeFromCart()
│   │   ├── clearCart()
│   │   ├── createOrder()
│   │   ├── getOrdersByUser()
│   │   ├── getOrderById()
│   │   ├── getReviewsByProduct()
│   │   └── addReview()
│   └── _core/                      # Core server infrastructure
│       ├── index.ts                # Server initialization
│       ├── context.ts              # tRPC context builder
│       ├── cookies.ts              # Cookie management
│       ├── env.ts                  # Environment variables
│       ├── trpc.ts                 # tRPC setup
│       ├── llm.ts                  # LLM integration
│       ├── imageGeneration.ts      # Image generation
│       ├── voiceTranscription.ts   # Voice to text
│       ├── notification.ts         # Notifications
│       ├── map.ts                  # Maps integration
│       ├── dataApi.ts              # Data API
│       └── systemRouter.ts         # System procedures
│
├── 📂 drizzle/                     # Database ORM Configuration
│   ├── schema.ts                   # Database schema definition
│   │   ├── users table
│   │   ├── categories table
│   │   ├── products table
│   │   ├── cartItems table
│   │   ├── orders table
│   │   ├── orderItems table
│   │   └── reviews table
│   ├── relations.ts                # Table relationships
│   ├── 0000_parallel_vulcan.sql    # Initial migration
│   ├── 0001_overjoyed_purple_man.sql # Schema migration
│   └── meta/                       # Migration metadata
│       ├── _journal.json
│       ├── 0000_snapshot.json
│       └── 0001_snapshot.json
│
├── 📂 storage/                     # S3 Storage Integration
│   └── (S3 helper functions for file storage)
│
├── 📂 shared/                      # Shared Code
│   └── const.ts                    # Shared constants
│
├── 📂 testing/                     # Python Testing Framework
│   ├── README.md                   # Testing framework documentation (500+ lines)
│   ├── requirements.txt            # Python dependencies
│   ├── pytest.ini                  # Pytest configuration
│   ├── .env                        # Testing environment variables
│   │
│   ├── src/
│   │   ├── __init__.py
│   │   │
│   │   ├── pages/                  # Page Object Model
│   │   │   ├── __init__.py
│   │   │   ├── base_page.py        # Base page class with common methods
│   │   │   ├── home_page.py        # Home page interactions
│   │   │   ├── login_page.py       # Login page interactions
│   │   │   ├── products_page.py    # Products page interactions
│   │   │   ├── cart_page.py        # Cart page interactions
│   │   │   └── checkout_page.py    # Checkout page interactions
│   │   │
│   │   ├── tests/                  # Test Cases
│   │   │   ├── __init__.py
│   │   │   ├── conftest.py         # Pytest fixtures and configuration
│   │   │   ├── test_login.py       # 8 login tests
│   │   │   ├── test_products.py    # 8 product tests
│   │   │   ├── test_cart.py        # 7 cart tests
│   │   │   └── test_checkout.py    # 10+ checkout tests
│   │   │
│   │   └── utils/                  # Utilities
│   │       ├── __init__.py
│   │       ├── driver_setup.py     # WebDriver configuration
│   │       ├── logger.py           # Logging utilities
│   │       └── test_data.json      # Test data fixtures
│   │
│   ├── jmeter/
│   │   └── load_test_plan.jmx      # JMeter performance test plan
│   │       ├── 50 virtual users
│   │       ├── 4 HTTP samplers
│   │       ├── Response assertions
│   │       └── Results listeners
│   │
│   └── reports/                    # Test Reports (generated)
│       ├── allure-results/         # Allure report data
│       ├── allure-report/          # Allure HTML report
│       └── jmeter_report/          # JMeter performance report
│
├── 📂 patches/                     # Dependency Patches
│   └── wouter@3.7.1.patch          # Router patch
│
└── 📂 .drizzle/                    # Drizzle metadata
    └── (Auto-generated files)
```

## 📋 Key Files Description

### Frontend (React + TypeScript)
- **App.tsx**: Main application component with routing setup
- **index.css**: Global styles with CSS variables for theming
- **const.ts**: Application constants (title, logo)
- **components/**: 60+ shadcn/ui components for UI building
- **pages/**: Page-level components (Home, NotFound, ComponentShowcase)
- **contexts/ThemeContext.tsx**: Theme management (light/dark mode)

### Backend (Express + tRPC)
- **routers.ts**: 15+ tRPC procedures for products, cart, orders, reviews
- **db.ts**: 20+ database query helper functions
- **schema.ts**: 7 database tables with relationships
- **_core/**: Server infrastructure (auth, cookies, LLM, storage, etc.)

### Testing (Python + Selenium)
- **Page Objects**: 6 page classes with 50+ methods
- **Test Cases**: 40+ tests across 4 test files
- **Fixtures**: conftest.py with 7+ pytest fixtures
- **JMeter**: Load test plan for 50-100 virtual users
- **Utilities**: Driver setup, logging, test data management

### Documentation
- **README.md** (500+ lines): Framework overview and usage
- **TESTING_GUIDE.md** (600+ lines): Setup and execution guide
- **PROJECT_SUMMARY.md**: Project overview and deliverables
- **Inline Comments**: Detailed comments in all source files

## 🔧 Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| **Frontend** | React | 19 |
| | TypeScript | Latest |
| | Tailwind CSS | 4 |
| | Vite | Latest |
| | shadcn/ui | Latest |
| **Backend** | Node.js | 22.13.0 |
| | Express | 4 |
| | tRPC | 11 |
| | Drizzle ORM | Latest |
| **Database** | MySQL/TiDB | Latest |
| **Testing** | Python | 3.8+ |
| | Selenium | 4.15.2 |
| | Pytest | 7.4.3 |
| | Allure | 2.13.2 |
| **CI/CD** | Jenkins | 2.300+ |
| **Performance** | JMeter | 5.5+ |

## 📊 Code Statistics

| Component | Files | Lines of Code |
|-----------|-------|---------------|
| Frontend Components | 70+ | 5,000+ |
| Backend Procedures | 1 | 100+ |
| Database Helpers | 1 | 200+ |
| Page Objects | 6 | 800+ |
| Test Cases | 4 | 600+ |
| Documentation | 3 | 1,500+ |
| **Total** | **85+** | **8,000+** |

## 🚀 Quick Start

### Extract Archive
```bash
tar -xzf automated-testing-suite-complete.tar.gz
cd automated-testing-suite
```

### Install Dependencies
```bash
# Frontend & Backend
pnpm install

# Testing Framework
cd testing
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Run Application
```bash
# Start dev server
pnpm dev

# Application runs on http://localhost:3000
```

### Run Tests
```bash
cd testing

# Run UI tests
pytest src/tests/ -v

# Run with Allure reporting
pytest src/tests/ --alluredir=reports/allure-results
allure serve reports/allure-results

# Run performance tests
jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/
```

### Setup Jenkins
1. Create new Pipeline job
2. Configure SCM to point to repository
3. Set script path to `Jenkinsfile`
4. Configure build triggers
5. Run pipeline

## 📚 Documentation Files

### In Archive
- **README.md** (testing/): Framework overview, usage, troubleshooting
- **TESTING_GUIDE.md** (root): Step-by-step setup and execution guide
- **PROJECT_SUMMARY.md** (root): Deliverables and project overview
- **todo.md** (root): Project tracking and status

### Generated During Setup
- **logs/**: Test execution logs
- **reports/**: Test reports (Allure, HTML, JMeter)

## 🔐 Configuration Files

### Environment Variables
- **.env** (testing/): BASE_URL, HEADLESS mode, wait times
- **drizzle.config.ts**: Database configuration
- **vite.config.ts**: Frontend build configuration
- **tsconfig.json**: TypeScript configuration

### Build Configuration
- **package.json**: Node.js scripts and dependencies
- **pnpm-lock.yaml**: Dependency lock file
- **components.json**: shadcn/ui configuration
- **.prettierrc**: Code formatting rules

## 📦 Dependencies Summary

### Frontend
- React 19, TypeScript, Tailwind CSS 4, Vite
- 60+ shadcn/ui components
- tRPC client, Wouter (routing)
- Lucide icons, Sonner (toast notifications)

### Backend
- Express 4, tRPC 11, Drizzle ORM
- MySQL2, SuperJSON
- Manus OAuth, LLM, Storage, Maps integration

### Testing
- Selenium 4.15.2, Pytest 7.4.3
- Allure Pytest 2.13.2, WebDriver Manager
- Python Requests, Pillow, python-dotenv

## ✅ What's Included

✅ Complete frontend application (React + TypeScript + Tailwind)  
✅ Complete backend API (Express + tRPC)  
✅ Database schema and migrations (Drizzle ORM)  
✅ 40+ Selenium UI tests with Page Object Model  
✅ JMeter performance test plan  
✅ Jenkins CI/CD pipeline  
✅ Allure & HTML reporting configuration  
✅ 1,500+ lines of documentation  
✅ Test data fixtures and utilities  
✅ Logging and error handling  

## ⚠️ What's Excluded

❌ node_modules/ (reinstall with `pnpm install`)  
❌ testing/venv/ (recreate with `python3 -m venv venv`)  
❌ .next/ build directory  
❌ dist/ build directory  
❌ __pycache__/ Python cache  
❌ .pytest_cache/ Pytest cache  
❌ *.pyc compiled Python files  

## 🎯 Next Steps

1. **Extract the archive**: `tar -xzf automated-testing-suite-complete.tar.gz`
2. **Install dependencies**: `pnpm install` and `pip install -r testing/requirements.txt`
3. **Configure environment**: Update `.env` files as needed
4. **Run tests**: `pytest testing/src/tests/ -v`
5. **Start application**: `pnpm dev`
6. **Setup Jenkins**: Follow TESTING_GUIDE.md for CI/CD setup

---

**Archive Created**: November 2025  
**Total Size**: 487 KB (compressed)  
**Format**: tar.gz  
**Compatibility**: Linux, macOS, Windows (with appropriate tools)
