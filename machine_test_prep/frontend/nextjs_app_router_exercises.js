/**
 * Next.js App Router - Complete Exercise Module
 * =============================================
 * 
 * Master Next.js 13+ App Router with hands-on exercises
 * Progress from basics to advanced patterns
 */

// ============================================================================
// EXERCISE 1: App Router Basics (10 minutes)
// ============================================================================

/**
 * CHALLENGE: Create basic App Router structure
 * 
 * TASKS:
 * 1. Create app/page.js - Home page
 * 2. Create app/about/page.js - About page
 * 3. Create app/layout.js - Root layout
 * 4. Add navigation between pages
 * 
 * CONCEPTS:
 * - File-based routing
 * - Layouts
 * - Link component
 */

// TODO: Implement the pages and layout

// ============================================================================
// EXERCISE 2: Server Components & Data Fetching (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Fetch data in Server Components
 * 
 * TASKS:
 * 1. Create app/posts/page.js
 * 2. Fetch posts from JSONPlaceholder API
 * 3. Display posts in a list
 * 4. Use async/await in Server Component
 * 
 * API: https://jsonplaceholder.typicode.com/posts
 * 
 * CONCEPTS:
 * - Server Components (default)
 * - async components
 * - fetch with cache options
 */

// TODO: Implement server component with data fetching

// ============================================================================
// EXERCISE 3: Dynamic Routes (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Create dynamic post detail page
 * 
 * TASKS:
 * 1. Create app/posts/[id]/page.js
 * 2. Fetch single post by ID
 * 3. Implement generateStaticParams for static generation
 * 4. Add generateMetadata for SEO
 * 
 * CONCEPTS:
 * - Dynamic segments [id]
 * - generateStaticParams
 * - generateMetadata
 */

// TODO: Implement dynamic route

// ============================================================================
// EXERCISE 4: Client Components & Interactivity (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Create interactive counter component
 * 
 * TASKS:
 * 1. Create components/Counter.js
 * 2. Use 'use client' directive
 * 3. Implement useState for counter
 * 4. Add increment/decrement buttons
 * 5. Use in a Server Component page
 * 
 * CONCEPTS:
 * - 'use client' directive
 * - Client vs Server Components
 * - Composition pattern
 */

// TODO: Implement client component

// ============================================================================
// EXERCISE 5: Route Handlers (API Routes) (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Create API endpoints
 * 
 * TASKS:
 * 1. Create app/api/todos/route.js
 * 2. Implement GET handler (return todos array)
 * 3. Implement POST handler (add new todo)
 * 4. Create app/api/todos/[id]/route.js
 * 5. Implement DELETE handler
 * 
 * CONCEPTS:
 * - Route Handlers
 * - GET, POST, DELETE methods
 * - NextRequest, NextResponse
 * - Dynamic route handlers
 */

// TODO: Implement route handlers

// ============================================================================
// EXERCISE 6: Loading & Error States (10 minutes)
// ============================================================================

/**
 * CHALLENGE: Add loading and error handling
 * 
 * TASKS:
 * 1. Create app/posts/loading.js
 * 2. Create app/posts/error.js
 * 3. Test loading state (slow API)
 * 4. Test error state (invalid API)
 * 
 * CONCEPTS:
 * - loading.js convention
 * - error.js convention
 * - Automatic error boundaries
 */

// TODO: Implement loading and error states

// ============================================================================
// EXERCISE 7: Server Actions (20 minutes)
// ============================================================================

/**
 * CHALLENGE: Implement form with Server Actions
 * 
 * TASKS:
 * 1. Create app/contact/page.js
 * 2. Create form with name, email, message
 * 3. Implement Server Action to handle submission
 * 4. Use 'use server' directive
 * 5. Show success message after submission
 * 6. Use useFormStatus for pending state
 * 
 * CONCEPTS:
 * - Server Actions
 * - 'use server' directive
 * - Form handling without API routes
 * - useFormStatus hook
 */

// TODO: Implement Server Action

// ============================================================================
// EXERCISE 8: Parallel Routes (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Create dashboard with parallel routes
 * 
 * TASKS:
 * 1. Create app/dashboard/layout.js
 * 2. Create app/dashboard/@analytics/page.js
 * 3. Create app/dashboard/@users/page.js
 * 4. Create app/dashboard/page.js (default)
 * 5. Render both slots in layout
 * 
 * CONCEPTS:
 * - @slot syntax
 * - Parallel Routes
 * - Independent loading/error states
 */

// TODO: Implement parallel routes

// ============================================================================
// EXERCISE 9: Intercepting Routes (Modals) (20 minutes)
// ============================================================================

/**
 * CHALLENGE: Create photo gallery with modal
 * 
 * TASKS:
 * 1. Create app/photos/page.js (grid of photos)
 * 2. Create app/photos/[id]/page.js (full page)
 * 3. Create app/photos/(..)photos/[id]/page.js (modal)
 * 4. Implement modal overlay
 * 5. Test navigation (soft vs hard)
 * 
 * CONCEPTS:
 * - Intercepting Routes
 * - (..) syntax
 * - Modal patterns
 * - Soft vs hard navigation
 */

// TODO: Implement intercepting routes

// ============================================================================
// EXERCISE 10: Complete Project - Blog with App Router (30 minutes)
// ============================================================================

/**
 * PROJECT: Full-featured blog application
 * 
 * REQUIREMENTS:
 * 1. Home page with post list (Server Component)
 * 2. Post detail page with comments
 * 3. Create post form (Server Action)
 * 4. Search functionality (Client Component)
 * 5. Loading states for all pages
 * 6. Error boundaries
 * 7. API routes for CRUD operations
 * 8. Proper SEO with metadata
 * 9. Responsive design
 * 10. TypeScript (optional)
 * 
 * FEATURES:
 * - Server-side rendering
 * - Static generation where possible
 * - Client-side interactivity
 * - Form handling with Server Actions
 * - Proper error handling
 */

// TODO: Build complete blog application

// ============================================================================
// SOLUTIONS
// ============================================================================

// SOLUTION 1: App Router Basics
const solution1 = `
// app/layout.js
export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <nav>
          <Link href="/">Home</Link>
          <Link href="/about">About</Link>
        </nav>
        {children}
      </body>
    </html>
  )
}

// app/page.js
export default function Home() {
  return <h1>Welcome to Next.js App Router</h1>
}

// app/about/page.js
export default function About() {
  return <h1>About Us</h1>
}
`;

// SOLUTION 2: Server Components & Data Fetching
const solution2 = `
// app/posts/page.js
async function getPosts() {
  const res = await fetch('https://jsonplaceholder.typicode.com/posts', {
    cache: 'no-store' // or 'force-cache' for caching
  })
  if (!res.ok) throw new Error('Failed to fetch')
  return res.json()
}

export default async function PostsPage() {
  const posts = await getPosts()
  
  return (
    <div>
      <h1>Posts</h1>
      <ul>
        {posts.map(post => (
          <li key={post.id}>
            <Link href={\`/posts/\${post.id}\`}>
              {post.title}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  )
}
`;

// SOLUTION 3: Dynamic Routes
const solution3 = `
// app/posts/[id]/page.js
async function getPost(id) {
  const res = await fetch(\`https://jsonplaceholder.typicode.com/posts/\${id}\`)
  if (!res.ok) throw new Error('Post not found')
  return res.json()
}

export async function generateStaticParams() {
  const posts = await fetch('https://jsonplaceholder.typicode.com/posts').then(r => r.json())
  return posts.slice(0, 10).map(post => ({ id: post.id.toString() }))
}

export async function generateMetadata({ params }) {
  const post = await getPost(params.id)
  return {
    title: post.title,
    description: post.body.substring(0, 160)
  }
}

export default async function PostPage({ params }) {
  const post = await getPost(params.id)
  
  return (
    <article>
      <h1>{post.title}</h1>
      <p>{post.body}</p>
    </article>
  )
}
`;

// SOLUTION 4: Client Components
const solution4 = `
// components/Counter.js
'use client'

import { useState } from 'react'

export default function Counter() {
  const [count, setCount] = useState(0)
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment</button>
      <button onClick={() => setCount(count - 1)}>Decrement</button>
      <button onClick={() => setCount(0)}>Reset</button>
    </div>
  )
}

// app/counter/page.js (Server Component)
import Counter from '@/components/Counter'

export default function CounterPage() {
  return (
    <div>
      <h1>Interactive Counter</h1>
      <Counter />
    </div>
  )
}
`;

// SOLUTION 5: Route Handlers
const solution5 = `
// app/api/todos/route.js
import { NextResponse } from 'next/server'

let todos = [
  { id: 1, title: 'Learn Next.js', done: false },
  { id: 2, title: 'Build a project', done: false }
]
let nextId = 3

export async function GET() {
  return NextResponse.json(todos)
}

export async function POST(request) {
  const body = await request.json()
  const newTodo = {
    id: nextId++,
    title: body.title,
    done: false
  }
  todos.push(newTodo)
  return NextResponse.json(newTodo, { status: 201 })
}

// app/api/todos/[id]/route.js
export async function DELETE(request, { params }) {
  const id = parseInt(params.id)
  todos = todos.filter(t => t.id !== id)
  return NextResponse.json({ message: 'Deleted' })
}
`;

// SOLUTION 6: Loading & Error States
const solution6 = `
// app/posts/loading.js
export default function Loading() {
  return (
    <div>
      <p>Loading posts...</p>
      <div className="spinner"></div>
    </div>
  )
}

// app/posts/error.js
'use client'

export default function Error({ error, reset }) {
  return (
    <div>
      <h2>Something went wrong!</h2>
      <p>{error.message}</p>
      <button onClick={() => reset()}>Try again</button>
    </div>
  )
}
`;

// SOLUTION 7: Server Actions
const solution7 = `
// app/contact/page.js
import { submitContact } from './actions'

export default function ContactPage() {
  return (
    <form action={submitContact}>
      <input name="name" placeholder="Name" required />
      <input name="email" type="email" placeholder="Email" required />
      <textarea name="message" placeholder="Message" required />
      <SubmitButton />
    </form>
  )
}

// app/contact/actions.js
'use server'

export async function submitContact(formData) {
  const name = formData.get('name')
  const email = formData.get('email')
  const message = formData.get('message')
  
  // Save to database
  console.log({ name, email, message })
  
  // Redirect or revalidate
  redirect('/contact/success')
}

// components/SubmitButton.js
'use client'

import { useFormStatus } from 'react-dom'

export function SubmitButton() {
  const { pending } = useFormStatus()
  
  return (
    <button type="submit" disabled={pending}>
      {pending ? 'Submitting...' : 'Submit'}
    </button>
  )
}
`;

// SOLUTION 8: Parallel Routes
const solution8 = `
// app/dashboard/layout.js
export default function DashboardLayout({ children, analytics, users }) {
  return (
    <div>
      <h1>Dashboard</h1>
      <div className="grid">
        <div>{analytics}</div>
        <div>{users}</div>
      </div>
      {children}
    </div>
  )
}

// app/dashboard/@analytics/page.js
async function getAnalytics() {
  // Fetch analytics data
  return { views: 1000, clicks: 500 }
}

export default async function Analytics() {
  const data = await getAnalytics()
  return (
    <div>
      <h2>Analytics</h2>
      <p>Views: {data.views}</p>
      <p>Clicks: {data.clicks}</p>
    </div>
  )
}

// app/dashboard/@users/page.js
async function getUsers() {
  return [
    { id: 1, name: 'John' },
    { id: 2, name: 'Jane' }
  ]
}

export default async function Users() {
  const users = await getUsers()
  return (
    <div>
      <h2>Users</h2>
      <ul>
        {users.map(user => <li key={user.id}>{user.name}</li>)}
      </ul>
    </div>
  )
}
`;

// SOLUTION 9: Intercepting Routes
const solution9 = `
// app/photos/page.js
const photos = [
  { id: 1, url: '/photo1.jpg' },
  { id: 2, url: '/photo2.jpg' }
]

export default function PhotosPage() {
  return (
    <div className="grid">
      {photos.map(photo => (
        <Link key={photo.id} href={\`/photos/\${photo.id}\`}>
          <img src={photo.url} alt="Photo" />
        </Link>
      ))}
    </div>
  )
}

// app/photos/[id]/page.js
export default function PhotoPage({ params }) {
  const photo = photos.find(p => p.id === parseInt(params.id))
  return (
    <div>
      <img src={photo.url} alt="Photo" style={{ width: '100%' }} />
    </div>
  )
}

// app/photos/(..)photos/[id]/page.js (Modal)
'use client'

import { useRouter } from 'next/navigation'

export default function PhotoModal({ params }) {
  const router = useRouter()
  const photo = photos.find(p => p.id === parseInt(params.id))
  
  return (
    <div className="modal-overlay" onClick={() => router.back()}>
      <div className="modal-content" onClick={e => e.stopPropagation()}>
        <button onClick={() => router.back()}>Close</button>
        <img src={photo.url} alt="Photo" />
      </div>
    </div>
  )
}
`;

/**
 * KEY CONCEPTS SUMMARY
 * ====================
 * 
 * 1. File-based Routing:
 *    - page.js = route
 *    - layout.js = shared UI
 *    - loading.js = loading state
 *    - error.js = error boundary
 * 
 * 2. Server vs Client Components:
 *    - Default = Server Component
 *    - 'use client' = Client Component
 *    - Server Components can't use hooks
 *    - Client Components can't be async
 * 
 * 3. Data Fetching:
 *    - fetch in Server Components
 *    - Automatic request deduplication
 *    - Cache control with fetch options
 * 
 * 4. Dynamic Routes:
 *    - [id] = dynamic segment
 *    - generateStaticParams = static generation
 *    - generateMetadata = SEO
 * 
 * 5. Route Handlers:
 *    - app/api/route.js
 *    - GET, POST, PUT, DELETE
 *    - NextRequest, NextResponse
 * 
 * 6. Server Actions:
 *    - 'use server' directive
 *    - Form handling without API
 *    - Mutations and revalidation
 * 
 * 7. Advanced Routing:
 *    - @slot = Parallel Routes
 *    - (..) = Intercepting Routes
 *    - Route Groups (folder)
 */

export default {
    solution1,
    solution2,
    solution3,
    solution4,
    solution5,
    solution6,
    solution7,
    solution8,
    solution9
}
