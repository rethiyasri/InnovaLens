export interface User {
  id: string
  email: string
  full_name: string
  avatar_url?: string
  is_verified: boolean
  role: string
  created_at: string
  last_login_at?: string
}

export interface Category {
  id: string
  name: string
  slug: string
  description?: string
  icon?: string
  parent_id?: string
}

export interface Patent {
  id: string
  patent_number: string
  title: string
  abstract: string
  owner: string
  publication_date: string
  status: string
  url: string
  similarity_score?: number
}

export interface Product {
  id: string
  name: string
  company: string
  category: string
  launch_year: number
  features: string
  price: number
  website: string
  similarity_score?: number
}

export interface Bookmark {
  id: string
  type: 'patent' | 'product'
  patent?: Patent
  product?: Product
  created_at: string
}

export interface Notification {
  id: string
  type: 'info' | 'success' | 'warning' | 'error'
  title: string
  message: string
  is_read: boolean
  created_at: string
}
