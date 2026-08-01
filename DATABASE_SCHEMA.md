# InnovaLens - Database Schema

## PostgreSQL Schema Design

### Entity Relationship Diagram

```
┌─────────────────┐       ┌─────────────────┐
│     users       │       │     roles       │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │◄──────│ id (PK)         │
│ email           │       │ name            │
│ password_hash   │       │ description     │
│ full_name       │       └─────────────────┘
│ avatar_url      │
│ google_id       │       ┌─────────────────┐
│ is_verified     │       │ user_roles      │
│ role_id (FK)    │◄──────│ user_id (FK)    │
│ created_at      │       │ role_id (FK)    │
│ updated_at      │       └─────────────────┘
│ last_login_at   │
│ is_active       │
└─────────────────┘
         │
         │
         ▼
┌─────────────────┐       ┌─────────────────┐
│     ideas       │       │   categories    │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │◄──────│ id (PK)         │
│ user_id (FK)    │       │ name            │
│ title           │       │ slug            │
│ description     │       │ description     │
│ category_id (FK)│       │ icon            │
│ status          │       │ parent_id (FK)  │
│ is_draft        │       └─────────────────┘
│ innovation_score│
│ created_at      │
│ updated_at      │
└─────────────────┘
         │
         │
         ▼
┌─────────────────┐       ┌─────────────────┐
│ idea_files      │       │   reports       │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │       │ id (PK)         │
│ idea_id (FK)    │◄──────│ idea_id (FK)    │
│ file_name       │       │ user_id (FK)    │
│ file_path       │       │ title           │
│ file_type       │       │ executive_summary│
│ file_size       │       │ innovation_score│
│ uploaded_at     │       │ market_gaps     │
└─────────────────┘       │ tech_recommend  │
                          │ ai_suggestions  │
                          │ generated_at    │
                          │ pdf_path        │
                          └─────────────────┘
                                   │
                                   │
                                   ▼
                          ┌─────────────────┐
                          │ report_patents  │
                          ├─────────────────┤
                          │ id (PK)         │
                          │ report_id (FK)  │
                          │ patent_id (FK)  │
                          │ similarity_score│
                          └─────────────────┘

┌─────────────────┐       ┌─────────────────┐
│    patents      │       │   products      │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │       │ id (PK)         │
│ patent_number   │       │ name            │
│ title           │       │ company         │
│ abstract        │       │ category        │
│ owner           │       │ launch_year     │
│ publication_date│       │ features        │
│ status          │       │ price           │
│ url             │       │ website         │
│ embedding_id    │       │ embedding_id    │
│ created_at      │       │ created_at      │
│ updated_at      │       │ updated_at      │
└─────────────────┘       └─────────────────┘

┌─────────────────┐       ┌─────────────────┐
│  bookmarks      │       │ search_history  │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │       │ id (PK)         │
│ user_id (FK)    │       │ user_id (FK)    │
│ patent_id (FK)  │       │ query           │
│ product_id (FK) │       │ search_type     │
│ created_at      │       │ results_count   │
└─────────────────┘       │ created_at      │
                          └─────────────────┘

┌─────────────────┐       ┌─────────────────┐
│  feedback       │       │  notifications  │
├─────────────────┤       ├─────────────────┤
│ id (PK)         │       │ id (PK)         │
│ user_id (FK)    │       │ user_id (FK)    │
│ type            │       │ type            │
│ content         │       │ title           │
│ rating          │       │ message         │
│ created_at      │       │ is_read         │
└─────────────────┘       │ created_at      │
                          └─────────────────┘

┌─────────────────┐
│  audit_logs     │
├─────────────────┤
│ id (PK)         │
│ user_id (FK)    │
│ action          │
│ entity_type     │
│ entity_id       │
│ ip_address      │
│ user_agent      │
│ created_at      │
└─────────────────┘
```

## Table Definitions

### 1. users
Stores user account information and authentication data.

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    full_name VARCHAR(255),
    avatar_url VARCHAR(500),
    google_id VARCHAR(255) UNIQUE,
    is_verified BOOLEAN DEFAULT FALSE,
    role_id UUID REFERENCES roles(id) DEFAULT 'user-role-id',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    last_login_at TIMESTAMP WITH TIME ZONE,
    is_active BOOLEAN DEFAULT TRUE,
    
    INDEX idx_users_email (email),
    INDEX idx_users_google_id (google_id),
    INDEX idx_users_created_at (created_at)
);

CREATE TRIGGER update_users_updated_at 
    BEFORE UPDATE ON users
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 2. roles
Defines user roles for RBAC.

```sql
CREATE TABLE roles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT,
    
    -- Default roles
    -- 'admin': Full system access
    -- 'user': Standard user access
    -- 'viewer': Read-only access
);
```

### 3. categories
Idea categories for organization.

```sql
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) UNIQUE NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    icon VARCHAR(50),
    parent_id UUID REFERENCES categories(id),
    
    INDEX idx_categories_slug (slug),
    INDEX idx_categories_parent_id (parent_id)
);
```

### 4. ideas
Stores user-submitted innovation ideas.

```sql
CREATE TABLE ideas (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    category_id UUID REFERENCES categories(id),
    status VARCHAR(50) DEFAULT 'draft', -- draft, analyzing, completed, archived
    is_draft BOOLEAN DEFAULT TRUE,
    innovation_score DECIMAL(5,2), -- 0.00 to 100.00
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_ideas_user_id (user_id),
    INDEX idx_ideas_category_id (category_id),
    INDEX idx_ideas_status (status),
    INDEX idx_ideas_created_at (created_at),
    INDEX idx_ideas_innovation_score (innovation_score)
);

CREATE TRIGGER update_ideas_updated_at 
    BEFORE UPDATE ON ideas
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 5. idea_files
Stores file attachments for ideas.

```sql
CREATE TABLE idea_files (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    idea_id UUID NOT NULL REFERENCES ideas(id) ON DELETE CASCADE,
    file_name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    file_type VARCHAR(50) NOT NULL, -- pdf, png, jpg, etc.
    file_size BIGINT NOT NULL,
    uploaded_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_idea_files_idea_id (idea_id)
);
```

### 6. patents
Stores patent data from external sources.

```sql
CREATE TABLE patents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patent_number VARCHAR(100) UNIQUE NOT NULL,
    title VARCHAR(500) NOT NULL,
    abstract TEXT,
    owner VARCHAR(255),
    publication_date DATE,
    status VARCHAR(50), -- granted, pending, expired, etc.
    url VARCHAR(500),
    embedding_id VARCHAR(100), -- Reference to ChromaDB embedding
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_patents_patent_number (patent_number),
    INDEX idx_patents_publication_date (publication_date),
    INDEX idx_patents_status (status),
    INDEX idx_patents_embedding_id (embedding_id)
);

CREATE TRIGGER update_patents_updated_at 
    BEFORE UPDATE ON patents
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 7. products
Stores product data from external sources.

```sql
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    company VARCHAR(255),
    category VARCHAR(100),
    launch_year INTEGER,
    features TEXT,
    price DECIMAL(10,2),
    website VARCHAR(500),
    embedding_id VARCHAR(100), -- Reference to ChromaDB embedding
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_products_name (name),
    INDEX idx_products_company (company),
    INDEX idx_products_category (category),
    INDEX idx_products_embedding_id (embedding_id)
);

CREATE TRIGGER update_products_updated_at 
    BEFORE UPDATE ON products
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();
```

### 8. reports
Stores generated innovation reports.

```sql
CREATE TABLE reports (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    idea_id UUID NOT NULL REFERENCES ideas(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    executive_summary TEXT,
    innovation_score DECIMAL(5,2),
    market_gaps JSONB,
    tech_recommend JSONB,
    ai_suggestions JSONB,
    similar_patents JSONB,
    similar_products JSONB,
    generated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    pdf_path VARCHAR(500),
    
    INDEX idx_reports_idea_id (idea_id),
    INDEX idx_reports_user_id (user_id),
    INDEX idx_reports_generated_at (generated_at)
);
```

### 9. report_patents
Links reports to patents with similarity scores.

```sql
CREATE TABLE report_patents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id UUID NOT NULL REFERENCES reports(id) ON DELETE CASCADE,
    patent_id UUID NOT NULL REFERENCES patents(id) ON DELETE CASCADE,
    similarity_score DECIMAL(5,2) NOT NULL, -- 0.00 to 100.00
    
    INDEX idx_report_patents_report_id (report_id),
    INDEX idx_report_patents_patent_id (patent_id),
    UNIQUE(report_id, patent_id)
);
```

### 10. bookmarks
User bookmarks for patents and products.

```sql
CREATE TABLE bookmarks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    patent_id UUID REFERENCES patents(id) ON DELETE CASCADE,
    product_id UUID REFERENCES products(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_bookmarks_user_id (user_id),
    INDEX idx_bookmarks_patent_id (patent_id),
    INDEX idx_bookmarks_product_id (product_id),
    CHECK (patent_id IS NOT NULL OR product_id IS NOT NULL)
);
```

### 11. search_history
Stores user search queries for analytics.

```sql
CREATE TABLE search_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    query TEXT NOT NULL,
    search_type VARCHAR(50) NOT NULL, -- patent, product, idea
    results_count INTEGER DEFAULT 0,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_search_history_user_id (user_id),
    INDEX idx_search_history_created_at (created_at)
);
```

### 12. feedback
User feedback and ratings.

```sql
CREATE TABLE feedback (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(50) NOT NULL, -- bug, feature, general
    content TEXT NOT NULL,
    rating INTEGER CHECK (rating >= 1 AND rating <= 5),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_feedback_user_id (user_id),
    INDEX idx_feedback_type (type),
    INDEX idx_feedback_created_at (created_at)
);
```

### 13. notifications
User notifications.

```sql
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type VARCHAR(50) NOT NULL, -- info, success, warning, error
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_notifications_user_id (user_id),
    INDEX idx_notifications_is_read (is_read),
    INDEX idx_notifications_created_at (created_at)
);
```

### 14. audit_logs
System audit logs for security and compliance.

```sql
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    action VARCHAR(100) NOT NULL, -- login, logout, create, update, delete
    entity_type VARCHAR(50) NOT NULL, -- user, idea, report, etc.
    entity_id UUID,
    ip_address INET,
    user_agent TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_audit_logs_user_id (user_id),
    INDEX idx_audit_logs_action (action),
    INDEX idx_audit_logs_entity_type (entity_type),
    INDEX idx_audit_logs_created_at (created_at)
);
```

## Redis Data Structures

### Session Storage
```
Key: session:{session_id}
Type: Hash
Fields:
  - user_id: UUID
  - created_at: timestamp
  - expires_at: timestamp
TTL: 30 minutes
```

### Rate Limiting
```
Key: rate_limit:{user_id}:{endpoint}
Type: String (counter)
TTL: 1 minute
```

### Cache - Patent Search Results
```
Key: cache:patent_search:{query_hash}
Type: JSON
TTL: 1 hour
```

### Cache - Product Search Results
```
Key: cache:product_search:{query_hash}
Type: JSON
TTL: 1 hour
```

### Cache - Similarity Results
```
Key: cache:similarity:{idea_id}
Type: JSON
TTL: 24 hours
```

## ChromaDB Collections

### patents_collection
Stores patent embeddings for semantic search.
```
- id: patent UUID
- embedding: 384-dimensional vector (all-MiniLM-L6-v2)
- metadata: {patent_number, title, owner, publication_date, status}
- documents: patent abstract
```

### products_collection
Stores product embeddings for semantic search.
```
- id: product UUID
- embedding: 384-dimensional vector (all-MiniLM-L6-v2)
- metadata: {name, company, category, launch_year}
- documents: product description/features
```

### ideas_collection
Stores idea embeddings for comparison.
```
- id: idea UUID
- embedding: 384-dimensional vector (all-MiniLM-L6-v2)
- metadata: {user_id, category_id, status}
- documents: idea title + description
```

## Indexes Summary

### Performance-Critical Indexes
- `users.email` - Authentication lookups
- `ideas.user_id` - User's ideas listing
- `ideas.status` - Dashboard filtering
- `reports.user_id` - User's reports
- `patents.embedding_id` - Vector DB references
- `products.embedding_id` - Vector DB references
- `search_history.user_id` - User analytics
- `notifications.user_id` - Notification display

## Data Integrity Constraints

### Foreign Key Constraints
- All foreign keys have ON DELETE CASCADE for user-owned data
- Referential integrity enforced at database level

### Check Constraints
- `innovation_score` between 0 and 100
- `rating` between 1 and 5
- At least one of patent_id or product_id in bookmarks

### Unique Constraints
- User emails must be unique
- Google IDs must be unique
- Patent numbers must be unique
- Category names and slugs must be unique

## Migration Strategy

### Initial Migration
1. Create roles table and insert default roles
2. Create categories table and insert default categories
3. Create all other tables
4. Create indexes
4. Create triggers

### Seed Data

#### Default Roles
```sql
INSERT INTO roles (id, name, description) VALUES
('admin-role-id', 'admin', 'Full system access'),
('user-role-id', 'user', 'Standard user access'),
('viewer-role-id', 'viewer', 'Read-only access');
```

#### Default Categories
```sql
INSERT INTO categories (name, slug, description, icon) VALUES
('Healthcare', 'healthcare', 'Medical and health-related innovations', 'heart'),
('Technology', 'technology', 'Software and hardware innovations', 'cpu'),
('Environment', 'environment', 'Sustainability and green technology', 'leaf'),
('Education', 'education', 'Learning and educational tools', 'book'),
('Finance', 'finance', 'Financial technology and services', 'dollar-sign'),
('Consumer', 'consumer', 'Consumer products and services', 'shopping-bag'),
('Industrial', 'industrial', 'Manufacturing and industrial solutions', 'factory'),
('Transportation', 'transportation', 'Mobility and transport innovations', 'car');
```

## Backup Strategy

### PostgreSQL Backups
- Daily full backups at 2 AM UTC
- Point-in-time recovery enabled
- Retention: 30 days

### Redis Backups
- RDB snapshots every 15 minutes
- AOF enabled for durability
- Retention: 7 days

### ChromaDB Backups
- Daily snapshots of vector database
- Export to persistent storage
- Retention: 30 days
