# InnovaLens - API Endpoints Documentation

## Base URL
- Development: `http://localhost:8000/api/v1`
- Production: `https://api.innovalens.com/api/v1`

## Authentication
Most endpoints require JWT authentication. Include the token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Response Format

### Success Response
```json
{
  "success": true,
  "data": { ... },
  "message": "Operation successful"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Error description",
    "details": { ... }
  }
}
```

---

## Authentication Endpoints

### POST /auth/register
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "full_name": "John Doe"
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid",
      "email": "user@example.com",
      "full_name": "John Doe",
      "is_verified": false,
      "created_at": "2024-01-01T00:00:00Z"
    },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  },
  "message": "User registered successfully"
}
```

### POST /auth/login
Authenticate user and return JWT tokens.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "user": {
      "id": "uuid",
      "email": "user@example.com",
      "full_name": "John Doe",
      "avatar_url": "https://...",
      "role": "user"
    },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  },
  "message": "Login successful"
}
```

### POST /auth/google
Authenticate with Google OAuth.

**Request Body:**
```json
{
  "id_token": "google_id_token"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "user": { ... },
    "access_token": "jwt_token",
    "refresh_token": "refresh_token"
  },
  "message": "Google authentication successful"
}
```

### POST /auth/refresh
Refresh access token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "refresh_token"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "access_token": "new_jwt_token",
    "refresh_token": "new_refresh_token"
  }
}
```

### POST /auth/logout
Logout user and invalidate tokens.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "Logout successful"
}
```

### POST /auth/forgot-password
Initiate password reset process.

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Password reset email sent"
}
```

### POST /auth/reset-password
Reset password with token.

**Request Body:**
```json
{
  "token": "reset_token",
  "new_password": "NewSecurePass123!"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Password reset successful"
}
```

### POST /auth/verify-email
Verify user email with token.

**Request Body:**
```json
{
  "token": "verification_token"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Email verified successfully"
}
```

---

## User Endpoints

### GET /users/me
Get current user profile.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "email": "user@example.com",
    "full_name": "John Doe",
    "avatar_url": "https://...",
    "is_verified": true,
    "role": "user",
    "created_at": "2024-01-01T00:00:00Z",
    "last_login_at": "2024-01-15T10:30:00Z"
  }
}
```

### PUT /users/me
Update current user profile.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "full_name": "John Updated",
  "avatar_url": "https://..."
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "email": "user@example.com",
    "full_name": "John Updated",
    "avatar_url": "https://...",
    "is_verified": true,
    "role": "user"
  },
  "message": "Profile updated successfully"
}
```

### PUT /users/me/password
Change user password.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "current_password": "OldPass123!",
  "new_password": "NewPass123!"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Password changed successfully"
}
```

---

## Category Endpoints

### GET /categories
Get all categories.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `parent_id` (optional): Filter by parent category

**Response (200):**
```json
{
  "success": true,
  "data": [
    {
      "id": "uuid",
      "name": "Healthcare",
      "slug": "healthcare",
      "description": "Medical and health-related innovations",
      "icon": "heart",
      "parent_id": null
    }
  ]
}
```

---

## Idea Endpoints

### GET /ideas
Get user's ideas with pagination.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1): Page number
- `limit` (default: 20): Items per page
- `status` (optional): Filter by status (draft, analyzing, completed, archived)
- `category_id` (optional): Filter by category
- `search` (optional): Search in title and description

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "title": "Smart Water Bottle",
        "description": "A smart water bottle...",
        "category": {
          "id": "uuid",
          "name": "Healthcare",
          "slug": "healthcare"
        },
        "status": "completed",
        "is_draft": false,
        "innovation_score": 78.5,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-02T00:00:00Z",
        "files_count": 2
      }
    ],
    "total": 45,
    "page": 1,
    "limit": 20,
    "pages": 3
  }
}
```

### GET /ideas/{id}
Get idea details by ID.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "title": "Smart Water Bottle",
    "description": "Detailed description...",
    "category": {
      "id": "uuid",
      "name": "Healthcare",
      "slug": "healthcare"
    },
    "status": "completed",
    "is_draft": false,
    "innovation_score": 78.5,
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-02T00:00:00Z",
    "files": [
      {
        "id": "uuid",
        "file_name": "sketch.png",
        "file_path": "/uploads/ideas/uuid/sketch.png",
        "file_type": "image",
        "file_size": 1024000,
        "uploaded_at": "2024-01-01T00:00:00Z"
      }
    ],
    "report": {
      "id": "uuid",
      "title": "Smart Water Bottle Report",
      "generated_at": "2024-01-02T00:00:00Z"
    }
  }
}
```

### POST /ideas
Create a new idea.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "title": "Smart Water Bottle",
  "description": "A smart water bottle that monitors hydration...",
  "category_id": "uuid",
  "is_draft": true
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "title": "Smart Water Bottle",
    "description": "A smart water bottle...",
    "category_id": "uuid",
    "status": "draft",
    "is_draft": true,
    "created_at": "2024-01-01T00:00:00Z"
  },
  "message": "Idea created successfully"
}
```

### PUT /ideas/{id}
Update an existing idea.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "title": "Updated Title",
  "description": "Updated description...",
  "category_id": "uuid",
  "is_draft": false
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "title": "Updated Title",
    "description": "Updated description...",
    "updated_at": "2024-01-02T00:00:00Z"
  },
  "message": "Idea updated successfully"
}
```

### DELETE /ideas/{id}
Delete an idea.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "Idea deleted successfully"
}
```

### POST /ideas/{id}/analyze
Trigger analysis for an idea.

**Headers:** `Authorization: Bearer <token>`

**Response (202):**
```json
{
  "success": true,
  "data": {
    "idea_id": "uuid",
    "status": "analyzing",
    "message": "Analysis started"
  }
}
```

### POST /ideas/{id}/files
Upload files for an idea.

**Headers:** `Authorization: Bearer <token>`

**Request:** `multipart/form-data`
- `files`: Array of files (PDF, PNG, JPG, JPEG)

**Response (201):**
```json
{
  "success": true,
  "data": {
    "files": [
      {
        "id": "uuid",
        "file_name": "document.pdf",
        "file_path": "/uploads/ideas/uuid/document.pdf",
        "file_type": "pdf",
        "file_size": 2048000
      }
    ]
  },
  "message": "Files uploaded successfully"
}
```

### DELETE /ideas/{id}/files/{file_id}
Delete a file from an idea.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "File deleted successfully"
}
```

---

## Report Endpoints

### GET /reports
Get user's reports with pagination.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)
- `idea_id` (optional): Filter by idea

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "idea_id": "uuid",
        "idea_title": "Smart Water Bottle",
        "title": "Smart Water Bottle Innovation Report",
        "innovation_score": 78.5,
        "generated_at": "2024-01-02T00:00:00Z",
        "pdf_path": "/uploads/reports/uuid/report.pdf"
      }
    ],
    "total": 30,
    "page": 1,
    "limit": 20
  }
}
```

### GET /reports/{id}
Get full report details.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "idea_id": "uuid",
    "idea_title": "Smart Water Bottle",
    "title": "Smart Water Bottle Innovation Report",
    "executive_summary": "This idea presents a novel approach...",
    "innovation_score": 78.5,
    "score_breakdown": {
      "novelty": 85,
      "market_uniqueness": 72,
      "feature_overlap": 65,
      "technology_overlap": 70,
      "complexity": 80,
      "potential_impact": 90
    },
    "market_gaps": {
      "missing_solutions": ["Elderly hydration monitoring"],
      "industries": ["Healthcare", "Senior Care"],
      "target_audience": ["Elderly people", "Caregivers"],
      "business_opportunities": ["Subscription service", "B2B healthcare"],
      "untapped_problems": ["Medication reminder integration"],
      "future_scope": ["AI-powered health predictions"]
    },
    "tech_recommend": {
      "programming_languages": ["Python", "JavaScript"],
      "frameworks": ["React Native", "FastAPI"],
      "cloud_providers": ["AWS", "Google Cloud"],
      "databases": ["PostgreSQL", "Redis"],
      "iot_components": ["Temperature sensors", "Bluetooth LE"],
      "ml_models": ["Time series forecasting"],
      "apis": ["Weather API", "Health APIs"]
    },
    "ai_suggestions": {
      "new_features": ["Medication tracking", "Integration with EHR"],
      "better_implementation": ["Use edge computing", "Offline mode"],
      "cost_reduction": ["3D printing", "Open-source sensors"],
      "alternative_technologies": ["Ultrasonic sensors", "Capacitive sensing"],
      "scalability": ["Cloud sync", "Multi-device support"],
      "business_models": ["Freemium", "B2B subscriptions"]
    },
    "similar_patents": [
      {
        "id": "uuid",
        "patent_number": "US1234567",
        "title": "Hydration Monitoring Device",
        "similarity_score": 82.5,
        "abstract": "A device for monitoring...",
        "owner": "Tech Corp",
        "publication_date": "2020-05-15",
        "status": "granted",
        "url": "https://patents.google.com/..."
      }
    ],
    "similar_products": [
      {
        "id": "uuid",
        "name": "HidrateSpark",
        "company": "Hidrate",
        "similarity_score": 75.0,
        "category": "Healthcare",
        "launch_year": 2018,
        "features": "LED reminders, app sync",
        "price": 49.99,
        "website": "https://hidratespark.com"
      }
    ],
    "generated_at": "2024-01-02T00:00:00Z",
    "pdf_path": "/uploads/reports/uuid/report.pdf"
  }
}
```

### POST /reports/{id}/download
Generate and download PDF report.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
Returns PDF file with `Content-Type: application/pdf`

### DELETE /reports/{id}
Delete a report.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "Report deleted successfully"
}
```

---

## Search Endpoints

### GET /search/patents
Search patents with semantic similarity.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `query` (required): Search query
- `page` (default: 1)
- `limit` (default: 20)
- `min_similarity` (default: 50): Minimum similarity score (0-100)
- `status` (optional): Filter by patent status
- `owner` (optional): Filter by owner
- `year_from` (optional): Filter by publication year (from)
- `year_to` (optional): Filter by publication year (to)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "query": "smart water bottle hydration",
    "items": [
      {
        "id": "uuid",
        "patent_number": "US1234567",
        "title": "Hydration Monitoring Device",
        "abstract": "A device for monitoring hydration levels...",
        "owner": "Tech Corp",
        "publication_date": "2020-05-15",
        "status": "granted",
        "url": "https://patents.google.com/...",
        "similarity_score": 82.5
      }
    ],
    "total": 156,
    "page": 1,
    "limit": 20
  }
}
```

### GET /search/products
Search products with semantic similarity.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `query` (required): Search query
- `page` (default: 1)
- `limit` (default: 20)
- `min_similarity` (default: 50): Minimum similarity score (0-100)
- `category` (optional): Filter by category
- `company` (optional): Filter by company
- `year_from` (optional): Filter by launch year (from)
- `year_to` (optional): Filter by launch year (to)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "query": "smart water bottle",
    "items": [
      {
        "id": "uuid",
        "name": "HidrateSpark",
        "company": "Hidrate",
        "category": "Healthcare",
        "launch_year": 2018,
        "features": "LED reminders, app sync, temperature tracking",
        "price": 49.99,
        "website": "https://hidratespark.com",
        "similarity_score": 75.0
      }
    ],
    "total": 45,
    "page": 1,
    "limit": 20
  }
}
```

### GET /search/similarity
Calculate similarity between two texts.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `text1` (required): First text
- `text2` (required): Second text

**Response (200):**
```json
{
  "success": true,
  "data": {
    "similarity_score": 78.5,
    "text1": "Smart water bottle for hydration",
    "text2": "Hydration monitoring device"
  }
}
```

---

## Patent Endpoints

### GET /patents/{id}
Get patent details.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "patent_number": "US1234567",
    "title": "Hydration Monitoring Device",
    "abstract": "Full abstract text...",
    "owner": "Tech Corp",
    "publication_date": "2020-05-15",
    "status": "granted",
    "url": "https://patents.google.com/...",
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

---

## Product Endpoints

### GET /products/{id}
Get product details.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "name": "HidrateSpark",
    "company": "Hidrate",
    "category": "Healthcare",
    "launch_year": 2018,
    "features": "LED reminders, app sync, temperature tracking",
    "price": 49.99,
    "website": "https://hidratespark.com",
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

---

## Bookmark Endpoints

### GET /bookmarks
Get user's bookmarks.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `type` (optional): Filter by type (patent, product)
- `page` (default: 1)
- `limit` (default: 20)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "type": "patent",
        "patent": {
          "id": "uuid",
          "patent_number": "US1234567",
          "title": "Hydration Monitoring Device",
          "similarity_score": 82.5
        },
        "created_at": "2024-01-01T00:00:00Z"
      }
    ],
    "total": 25,
    "page": 1,
    "limit": 20
  }
}
```

### POST /bookmarks
Add a bookmark.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "patent_id": "uuid",
  "product_id": null
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "patent_id": "uuid",
    "created_at": "2024-01-01T00:00:00Z"
  },
  "message": "Bookmark added successfully"
}
```

### DELETE /bookmarks/{id}
Remove a bookmark.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "Bookmark removed successfully"
}
```

---

## Compare Endpoints

### POST /compare/ideas
Compare two ideas.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "idea_id_1": "uuid",
  "idea_id_2": "uuid"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "idea_1": {
      "id": "uuid",
      "title": "Smart Water Bottle",
      "innovation_score": 78.5
    },
    "idea_2": {
      "id": "uuid",
      "title": "Hydration Watch",
      "innovation_score": 72.0
    },
    "similarity_score": 65.0,
    "comparison": {
      "novelty_diff": 8.5,
      "market_diff": 5.0,
      "tech_diff": 10.0
    }
  }
}
```

---

## Analytics Endpoints

### GET /analytics/dashboard
Get dashboard analytics for current user.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "total_ideas": 15,
    "total_reports": 12,
    "avg_innovation_score": 75.5,
    "most_searched_categories": [
      { "category": "Healthcare", "count": 45 },
      { "category": "Technology", "count": 32 }
    ],
    "recent_activity": [
      { "type": "idea_created", "date": "2024-01-15T10:00:00Z" },
      { "type": "report_generated", "date": "2024-01-14T15:30:00Z" }
    ],
    "score_history": [
      { "date": "2024-01-01", "score": 70.0 },
      { "date": "2024-01-08", "score": 75.5 }
    ],
    "idea_analytics": {
      "by_status": {
        "draft": 3,
        "analyzing": 1,
        "completed": 10,
        "archived": 1
      },
      "by_category": {
        "Healthcare": 8,
        "Technology": 5,
        "Environment": 2
      }
    },
    "patent_analytics": {
      "total_searches": 156,
      "avg_similarity": 68.5,
      "top_patents": [
        { "patent_number": "US1234567", "views": 25 }
      ]
    }
  }
}
```

### GET /analytics/export
Export analytics data as CSV.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `type` (required): Type of data (ideas, reports, searches, bookmarks)
- `date_from` (optional): Start date
- `date_to` (optional): End date

**Response (200):**
Returns CSV file with `Content-Type: text/csv`

---

## Notification Endpoints

### GET /notifications
Get user notifications.

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `unread_only` (default: false): Filter by unread status
- `page` (default: 1)
- `limit` (default: 20)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "type": "success",
        "title": "Report Generated",
        "message": "Your innovation report is ready",
        "is_read": false,
        "created_at": "2024-01-15T10:00:00Z"
      }
    ],
    "total": 10,
    "unread_count": 5
  }
}
```

### PUT /notifications/{id}/read
Mark notification as read.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "Notification marked as read"
}
```

### PUT /notifications/read-all
Mark all notifications as read.

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "All notifications marked as read"
}
```

---

## Feedback Endpoints

### POST /feedback
Submit user feedback.

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "type": "feature",
  "content": "I would like to see...",
  "rating": 5
}
```

**Response (201):**
```json
{
  "success": true,
  "message": "Feedback submitted successfully"
}
```

---

## Admin Endpoints

### GET /admin/users
Get all users (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)
- `search` (optional): Search by email or name
- `role` (optional): Filter by role

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "email": "user@example.com",
        "full_name": "John Doe",
        "role": "user",
        "is_verified": true,
        "is_active": true,
        "created_at": "2024-01-01T00:00:00Z",
        "last_login_at": "2024-01-15T10:00:00Z",
        "ideas_count": 15,
        "reports_count": 12
      }
    ],
    "total": 150,
    "page": 1,
    "limit": 20
  }
}
```

### PUT /admin/users/{id}/role
Update user role (admin only).

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "role": "admin"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "User role updated successfully"
}
```

### PUT /admin/users/{id}/status
Activate/deactivate user (admin only).

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "is_active": false
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "User status updated successfully"
}
```

### DELETE /admin/users/{id}
Delete user (admin only).

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "message": "User deleted successfully"
}
```

### GET /admin/reports
Get all reports (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)
- `user_id` (optional): Filter by user

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "user_email": "user@example.com",
        "idea_title": "Smart Water Bottle",
        "innovation_score": 78.5,
        "generated_at": "2024-01-02T00:00:00Z"
      }
    ],
    "total": 500,
    "page": 1,
    "limit": 20
  }
}
```

### GET /admin/patents
Manage patent database (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "patent_number": "US1234567",
        "title": "Hydration Monitoring Device",
        "owner": "Tech Corp",
        "publication_date": "2020-05-15",
        "status": "granted"
      }
    ],
    "total": 10000,
    "page": 1,
    "limit": 20
  }
}
```

### POST /admin/patents
Add patent to database (admin only).

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "patent_number": "US1234567",
  "title": "Hydration Monitoring Device",
  "abstract": "Abstract text...",
  "owner": "Tech Corp",
  "publication_date": "2020-05-15",
  "status": "granted",
  "url": "https://patents.google.com/..."
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "patent_number": "US1234567"
  },
  "message": "Patent added successfully"
}
```

### GET /admin/products
Manage product database (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "name": "HidrateSpark",
        "company": "Hidrate",
        "category": "Healthcare",
        "launch_year": 2018
      }
    ],
    "total": 5000,
    "page": 1,
    "limit": 20
  }
}
```

### POST /admin/products
Add product to database (admin only).

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "name": "HidrateSpark",
  "company": "Hidrate",
  "category": "Healthcare",
  "launch_year": 2018,
  "features": "LED reminders, app sync",
  "price": 49.99,
  "website": "https://hidratespark.com"
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "name": "HidrateSpark"
  },
  "message": "Product added successfully"
}
```

### GET /admin/analytics
Get system-wide analytics (admin only).

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "total_users": 1500,
    "active_users": 1200,
    "total_ideas": 5000,
    "total_reports": 4500,
    "avg_innovation_score": 72.5,
    "patents_in_database": 10000,
    "products_in_database": 5000,
    "total_searches": 50000,
    "user_growth": [
      { "date": "2024-01-01", "count": 1000 },
      { "date": "2024-01-08", "count": 1200 },
      { "date": "2024-01-15", "count": 1500 }
    ],
    "report_generation_trend": [
      { "date": "2024-01-01", "count": 50 },
      { "date": "2024-01-08", "count": 75 },
      { "date": "2024-01-15", "count": 100 }
    ],
    "top_categories": [
      { "category": "Healthcare", "count": 2000 },
      { "category": "Technology", "count": 1500 }
    ]
  }
}
```

### GET /admin/logs
Get system audit logs (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 50)
- `action` (optional): Filter by action
- `entity_type` (optional): Filter by entity type
- `user_id` (optional): Filter by user
- `date_from` (optional): Start date
- `date_to` (optional): End date

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "user_id": "uuid",
        "user_email": "user@example.com",
        "action": "login",
        "entity_type": "user",
        "entity_id": "uuid",
        "ip_address": "192.168.1.1",
        "user_agent": "Mozilla/5.0...",
        "created_at": "2024-01-15T10:00:00Z"
      }
    ],
    "total": 10000,
    "page": 1,
    "limit": 50
  }
}
```

### GET /admin/feedback
Get all feedback (admin only).

**Headers:** `Authorization: Bearer <token>`

**Query Parameters:**
- `page` (default: 1)
- `limit` (default: 20)
- `type` (optional): Filter by type

**Response (2500):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "user_email": "user@example.com",
        "type": "feature",
        "content": "I would like to see...",
        "rating": 5,
        "created_at": "2024-01-15T10:00:00Z"
      }
    ],
    "total": 250,
    "page": 1,
    "limit": 20
  }
}
```

### GET /admin/settings
Get system settings (admin only).

**Headers:** `Authorization: Bearer <token>`

**Response (200):**
```json
{
  "success": true,
  "data": {
    "maintenance_mode": false,
    "max_file_size": 10485760,
    "allowed_file_types": ["pdf", "png", "jpg", "jpeg"],
    "rate_limit_per_minute": 60,
    "openai_api_configured": true
  }
}
```

### PUT /admin/settings
Update system settings (admin only).

**Headers:** `Authorization: Bearer <token>`

**Request Body:**
```json
{
  "maintenance_mode": false,
  "max_file_size": 10485760,
  "rate_limit_per_minute": 60
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Settings updated successfully"
}
```

---

## Health Check

### GET /health
Health check endpoint (no authentication required).

**Response (200):**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:00:00Z",
  "services": {
    "database": "healthy",
    "redis": "healthy",
    "chromadb": "healthy"
  }
}
```

---

## Rate Limiting

- **Authenticated users**: 100 requests per minute
- **Unauthenticated users**: 30 requests per minute
- **Admin users**: 200 requests per minute

Rate limit headers are included in responses:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642245600
```

---

## Error Codes

| Code | Description |
|------|-------------|
| AUTH_001 | Invalid credentials |
| AUTH_002 | Token expired |
| AUTH_003 | Invalid token |
| AUTH_004 | User not verified |
| AUTH_005 | Email already exists |
| VAL_001 | Validation error |
| VAL_002 | Invalid file type |
| VAL_003 | File too large |
| RES_001 | Resource not found |
| RES_002 | Resource already exists |
| PERM_001 | Permission denied |
| PERM_002 | Admin access required |
| SRV_001 | Internal server error |
| SRV_002 | Service unavailable |
| SRV_003 | External API error |
| RATE_001 | Rate limit exceeded |

---

## Pagination

All list endpoints support pagination with the following query parameters:
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)

Response includes pagination metadata:
```json
{
  "total": 100,
  "page": 1,
  "limit": 20,
  "pages": 5
}
```

---

## Filtering and Sorting

### Common Query Parameters
- `search`: Full-text search
- `sort_by`: Field to sort by
- `sort_order`: `asc` or `desc` (default: `desc`)
- `date_from`: Filter by date range (start)
- `date_to`: Filter by date range (end)

---

## File Upload

### Supported File Types
- PDF: `.pdf`
- Images: `.png`, `.jpg`, `.jpeg`

### Maximum File Size
- Default: 10MB
- Configurable via admin settings

### Upload Endpoint

**Request:** `multipart/form-data`
```
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary

------WebKitFormBoundary
Content-Disposition: form-data; name="files"; filename="document.pdf"
Content-Type: application/pdf

[file content]
------WebKitFormBoundary--
```
