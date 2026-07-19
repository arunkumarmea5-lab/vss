# VSS - Shareholder & Folio Management CRM

A lightweight Customer Relationship Management system for tracking shareholders, companies, folios, and case management.

## Features

- **Shareholder Management** - Add and manage shareholders
- **Company Tracking** - Register companies and their details
- **Folio Management** - Create and track folio numbers
- **Document Management** - Upload and store documents
- **Reminder System** - Automated email reminders for pending cases
- **Email Tracking** - Track email communications
- **Dashboard** - Real-time overview of pending cases
- **Search & Export** - Find cases by folio and export to Excel

## Tech Stack

- **Backend**: Python with FastAPI
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Task Queue**: Celery (for reminders)

## Project Structure

```
vss/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── main.py      # Application entry point
│   │   ├── config.py    # Configuration settings
│   │   ├── models.py    # Database models
│   │   ├── schemas.py   # Pydantic schemas
│   │   ├── database.py  # Database connection
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── shareholders.py
│   │   │   ├── companies.py
│   │   │   ├── folios.py
│   │   │   ├── documents.py
│   │   │   ├── cases.py
│   │   │   └── dashboard.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── email_service.py
│   │   │   ├── reminder_service.py
│   │   │   └── export_service.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── helpers.py
│   ├── requirements.txt
│   ├── .env.example
│   └── celery_app.py    # Celery task queue
├── frontend/            # Static files & templates
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── main.js
│   │   └── images/
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── shareholders.html
│       ├── companies.html
│       ├── folios.html
│       ├── documents.html
│       ├── cases.html
│       └── dashboard.html
├── tests/               # Unit & integration tests
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_services.py
│   └── conftest.py
├── scripts/             # Development utilities
│   ├── seed_db.py
│   ├── init_db.py
│   └── run_dev.sh
├── docker-compose.yml   # Local development stack
├── Dockerfile
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9+
- pip or poetry
- PostgreSQL (optional, SQLite for dev)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/arunkumarmea5-lab/vss.git
   cd vss
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Setup environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   python scripts/init_db.py
   ```

6. **Run development server**
   ```bash
   python app/main.py
   ```
   
   Server will be available at `http://localhost:8000`

### Using Docker Compose

```bash
docker-compose up -d
```

## API Endpoints

### Shareholders
- `POST /api/shareholders` - Create shareholder
- `GET /api/shareholders` - List all shareholders
- `GET /api/shareholders/{id}` - Get shareholder details
- `PUT /api/shareholders/{id}` - Update shareholder
- `DELETE /api/shareholders/{id}` - Delete shareholder

### Companies
- `POST /api/companies` - Create company
- `GET /api/companies` - List all companies
- `GET /api/companies/{id}` - Get company details
- `PUT /api/companies/{id}` - Update company

### Folios
- `POST /api/folios` - Create folio
- `GET /api/folios` - List all folios
- `GET /api/folios/{folio_number}` - Search by folio number
- `PUT /api/folios/{id}` - Update folio

### Documents
- `POST /api/documents/upload` - Upload document
- `GET /api/documents/{folio_id}` - Get documents for folio
- `DELETE /api/documents/{id}` - Delete document

### Cases
- `POST /api/cases` - Create case
- `GET /api/cases` - List all cases
- `GET /api/cases/pending` - Get pending cases
- `PUT /api/cases/{id}` - Update case status

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/dashboard/pending-cases` - Get pending cases summary

## Database Schema

Key tables:
- `shareholders` - Shareholder information
- `companies` - Company details
- `folios` - Folio records
- `cases` - Case tracking
- `documents` - Document references
- `reminders` - Reminder schedules

## Testing

```bash
pytest tests/
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests
4. Submit a pull request

## License

MIT
