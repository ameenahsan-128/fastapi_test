/**
 * React Hooks - Complete Exercise Module
 * =======================================
 * 
 * Master React Hooks with hands-on exercises
 * From basics to advanced patterns
 */

// ============================================================================
// EXERCISE 1: useState - State Management (10 minutes)
// ============================================================================

/**
 * CHALLENGE: Build interactive components with useState
 * 
 * TASKS:
 * 1. Create a counter component
 * 2. Create a form with controlled inputs
 * 3. Create a toggle component
 * 4. Handle multiple state variables
 * 
 * CONCEPTS:
 * - useState hook
 * - State updates
 * - Controlled components
 */

// TODO: Implement useState examples

// ============================================================================
// EXERCISE 2: useEffect - Side Effects (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Handle side effects with useEffect
 * 
 * TASKS:
 * 1. Fetch data from API on mount
 * 2. Add event listener with cleanup
 * 3. Create a timer with cleanup
 * 4. Sync with localStorage
 * 
 * CONCEPTS:
 * - useEffect hook
 * - Dependency array
 * - Cleanup functions
 * - Effect timing
 */

// TODO: Implement useEffect examples

// ============================================================================
// EXERCISE 3: useContext - Global State (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Share state across components
 * 
 * TASKS:
 * 1. Create ThemeContext (light/dark)
 * 2. Create ThemeProvider component
 * 3. Use theme in multiple components
 * 4. Add toggle theme functionality
 * 
 * CONCEPTS:
 * - createContext
 * - useContext hook
 * - Context Provider
 * - Prop drilling solution
 */

// TODO: Implement useContext example

// ============================================================================
// EXERCISE 4: useReducer - Complex State (20 minutes)
// ============================================================================

/**
 * CHALLENGE: Manage complex state with useReducer
 * 
 * TASKS:
 * 1. Create shopping cart with useReducer
 * 2. Implement actions: ADD_ITEM, REMOVE_ITEM, UPDATE_QUANTITY, CLEAR_CART
 * 3. Calculate total price
 * 4. Display cart items
 * 
 * CONCEPTS:
 * - useReducer hook
 * - Reducer function
 * - Action types
 * - Complex state logic
 */

// TODO: Implement useReducer example

// ============================================================================
// EXERCISE 5: useMemo - Performance Optimization (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Optimize expensive calculations
 * 
 * TASKS:
 * 1. Create component with expensive calculation
 * 2. Use useMemo to memoize result
 * 3. Compare performance with/without useMemo
 * 4. Understand when to use useMemo
 * 
 * CONCEPTS:
 * - useMemo hook
 * - Memoization
 * - Performance optimization
 * - Dependency array
 */

// TODO: Implement useMemo example

// ============================================================================
// EXERCISE 6: useCallback - Memoized Functions (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Prevent unnecessary re-renders
 * 
 * TASKS:
 * 1. Create parent with callback prop
 * 2. Use useCallback to memoize function
 * 3. Pass to memoized child component
 * 4. Verify re-render prevention
 * 
 * CONCEPTS:
 * - useCallback hook
 * - Function memoization
 * - React.memo
 * - Referential equality
 */

// TODO: Implement useCallback example

// ============================================================================
// EXERCISE 7: useRef - DOM & Persistent Values (15 minutes)
// ============================================================================

/**
 * CHALLENGE: Work with refs
 * 
 * TASKS:
 * 1. Focus input on mount
 * 2. Store previous value
 * 3. Create interval without re-renders
 * 4. Measure element dimensions
 * 
 * CONCEPTS:
 * - useRef hook
 * - DOM manipulation
 * - Persistent values
 * - Ref vs State
 */

// TODO: Implement useRef examples

// ============================================================================
// EXERCISE 8: Custom Hooks (20 minutes)
// ============================================================================

/**
 * CHALLENGE: Create reusable custom hooks
 * 
 * TASKS:
 * 1. Create useLocalStorage hook
 * 2. Create useFetch hook
 * 3. Create useDebounce hook
 * 4. Create useWindowSize hook
 * 
 * CONCEPTS:
 * - Custom hooks
 * - Hook composition
 * - Reusability
 * - Naming convention (use*)
 */

// TODO: Implement custom hooks

// ============================================================================
// EXERCISE 9: Performance Patterns (20 minutes)
// ============================================================================

/**
 * CHALLENGE: Optimize React components
 * 
 * TASKS:
 * 1. Use React.memo for component memoization
 * 2. Combine useMemo and useCallback
 * 3. Implement virtualization for long lists
 * 4. Use lazy loading with Suspense
 * 
 * CONCEPTS:
 * - React.memo
 * - Performance profiling
 * - Code splitting
 * - Lazy loading
 */

// TODO: Implement performance patterns

// ============================================================================
// EXERCISE 10: Complete Project - Todo App (30 minutes)
// ============================================================================

/**
 * PROJECT: Full-featured Todo application
 * 
 * REQUIREMENTS:
 * 1. Add/edit/delete todos
 * 2. Mark as complete
 * 3. Filter (all/active/completed)
 * 4. Persist to localStorage
 * 5. Dark/light theme
 * 6. Search functionality
 * 7. Optimized performance
 * 
 * USE:
 * - useState for todos
 * - useEffect for localStorage sync
 * - useContext for theme
 * - useReducer for complex actions
 * - useMemo for filtered lists
 * - useCallback for event handlers
 * - Custom hooks for reusable logic
 */

// TODO: Build complete todo app

// ============================================================================
// SOLUTIONS
// ============================================================================

// SOLUTION 1: useState
const Solution1 = `
import { useState } from 'react'

// Counter
function Counter() {
  const [count, setCount] = useState(0)
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>+</button>
      <button onClick={() => setCount(count - 1)}>-</button>
      <button onClick={() => setCount(0)}>Reset</button>
    </div>
  )
}

// Form with controlled inputs
function Form() {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    message: ''
  })
  
  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }
  
  const handleSubmit = (e) => {
    e.preventDefault()
    console.log(formData)
  }
  
  return (
    <form onSubmit={handleSubmit}>
      <input name="name" value={formData.name} onChange={handleChange} />
      <input name="email" value={formData.email} onChange={handleChange} />
      <textarea name="message" value={formData.message} onChange={handleChange} />
      <button type="submit">Submit</button>
    </form>
  )
}

// Toggle
function Toggle() {
  const [isOn, setIsOn] = useState(false)
  
  return (
    <button onClick={() => setIsOn(!isOn)}>
      {isOn ? 'ON' : 'OFF'}
    </button>
  )
}
`;

// SOLUTION 2: useEffect
const Solution2 = `
import { useState, useEffect } from 'react'

// Fetch data on mount
function UserList() {
  const [users, setUsers] = useState([])
  const [loading, setLoading] = useState(true)
  
  useEffect(() => {
    fetch('https://jsonplaceholder.typicode.com/users')
      .then(res => res.json())
      .then(data => {
        setUsers(data)
        setLoading(false)
      })
  }, []) // Empty array = run once on mount
  
  if (loading) return <p>Loading...</p>
  
  return (
    <ul>
      {users.map(user => <li key={user.id}>{user.name}</li>)}
    </ul>
  )
}

// Event listener with cleanup
function WindowSize() {
  const [size, setSize] = useState({ width: window.innerWidth, height: window.innerHeight })
  
  useEffect(() => {
    const handleResize = () => {
      setSize({ width: window.innerWidth, height: window.innerHeight })
    }
    
    window.addEventListener('resize', handleResize)
    
    // Cleanup function
    return () => window.removeEventListener('resize', handleResize)
  }, [])
  
  return <p>{size.width} x {size.height}</p>
}

// Timer with cleanup
function Timer() {
  const [seconds, setSeconds] = useState(0)
  
  useEffect(() => {
    const interval = setInterval(() => {
      setSeconds(s => s + 1)
    }, 1000)
    
    return () => clearInterval(interval)
  }, [])
  
  return <p>Seconds: {seconds}</p>
}

// Sync with localStorage
function PersistentCounter() {
  const [count, setCount] = useState(() => {
    const saved = localStorage.getItem('count')
    return saved ? parseInt(saved) : 0
  })
  
  useEffect(() => {
    localStorage.setItem('count', count)
  }, [count])
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>+</button>
    </div>
  )
}
`;

// SOLUTION 3: useContext
const Solution3 = `
import { createContext, useContext, useState } from 'react'

// Create context
const ThemeContext = createContext()

// Provider component
function ThemeProvider({ children }) {
  const [theme, setTheme] = useState('light')
  
  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light')
  }
  
  return (
    <ThemeContext.Provider value={{ theme, toggleTheme }}>
      {children}
    </ThemeContext.Provider>
  )
}

// Custom hook for using theme
function useTheme() {
  const context = useContext(ThemeContext)
  if (!context) {
    throw new Error('useTheme must be used within ThemeProvider')
  }
  return context
}

// Component using theme
function ThemedButton() {
  const { theme, toggleTheme } = useTheme()
  
  return (
    <button
      onClick={toggleTheme}
      style={{
        background: theme === 'light' ? '#fff' : '#333',
        color: theme === 'light' ? '#333' : '#fff'
      }}
    >
      Toggle Theme ({theme})
    </button>
  )
}

// App
function App() {
  return (
    <ThemeProvider>
      <ThemedButton />
    </ThemeProvider>
  )
}
`;

// SOLUTION 4: useReducer
const Solution4 = `
import { useReducer } from 'react'

// Reducer function
function cartReducer(state, action) {
  switch (action.type) {
    case 'ADD_ITEM':
      const existing = state.items.find(item => item.id === action.payload.id)
      if (existing) {
        return {
          ...state,
          items: state.items.map(item =>
            item.id === action.payload.id
              ? { ...item, quantity: item.quantity + 1 }
              : item
          )
        }
      }
      return {
        ...state,
        items: [...state.items, { ...action.payload, quantity: 1 }]
      }
    
    case 'REMOVE_ITEM':
      return {
        ...state,
        items: state.items.filter(item => item.id !== action.payload)
      }
    
    case 'UPDATE_QUANTITY':
      return {
        ...state,
        items: state.items.map(item =>
          item.id === action.payload.id
            ? { ...item, quantity: action.payload.quantity }
            : item
        )
      }
    
    case 'CLEAR_CART':
      return { items: [] }
    
    default:
      return state
  }
}

// Shopping Cart component
function ShoppingCart() {
  const [state, dispatch] = useReducer(cartReducer, { items: [] })
  
  const addItem = (product) => {
    dispatch({ type: 'ADD_ITEM', payload: product })
  }
  
  const removeItem = (id) => {
    dispatch({ type: 'REMOVE_ITEM', payload: id })
  }
  
  const total = state.items.reduce((sum, item) => sum + item.price * item.quantity, 0)
  
  return (
    <div>
      <h2>Shopping Cart</h2>
      {state.items.map(item => (
        <div key={item.id}>
          <span>{item.name} x {item.quantity}</span>
          <button onClick={() => removeItem(item.id)}>Remove</button>
        </div>
      ))}
      <p>Total: ${total.toFixed(2)}</p>
      <button onClick={() => dispatch({ type: 'CLEAR_CART' })}>Clear Cart</button>
    </div>
  )
}
`;

// SOLUTION 5: useMemo
const Solution5 = `
import { useState, useMemo } from 'react'

function ExpensiveComponent() {
  const [count, setCount] = useState(0)
  const [input, setInput] = useState('')
  
  // Expensive calculation
  const expensiveCalculation = (num) => {
    console.log('Calculating...')
    let result = 0
    for (let i = 0; i < 1000000000; i++) {
      result += num
    }
    return result
  }
  
  // Memoize the result
  const calculatedValue = useMemo(() => {
    return expensiveCalculation(count)
  }, [count]) // Only recalculate when count changes
  
  return (
    <div>
      <input value={input} onChange={(e) => setInput(e.target.value)} />
      <button onClick={() => setCount(count + 1)}>Increment</button>
      <p>Calculated: {calculatedValue}</p>
    </div>
  )
}

// Filtering large list
function FilteredList({ items }) {
  const [filter, setFilter] = useState('')
  
  const filteredItems = useMemo(() => {
    console.log('Filtering...')
    return items.filter(item => 
      item.name.toLowerCase().includes(filter.toLowerCase())
    )
  }, [items, filter])
  
  return (
    <div>
      <input value={filter} onChange={(e) => setFilter(e.target.value)} />
      <ul>
        {filteredItems.map(item => <li key={item.id}>{item.name}</li>)}
      </ul>
    </div>
  )
}
`;

// SOLUTION 6: useCallback
const Solution6 = `
import { useState, useCallback, memo } from 'react'

// Memoized child component
const ChildComponent = memo(({ onClick, name }) => {
  console.log('Child rendered:', name)
  return <button onClick={onClick}>Click {name}</button>
})

function ParentComponent() {
  const [count, setCount] = useState(0)
  const [other, setOther] = useState(0)
  
  // Without useCallback - creates new function on every render
  const handleClick1 = () => {
    console.log('Clicked 1')
  }
  
  // With useCallback - memoizes function
  const handleClick2 = useCallback(() => {
    console.log('Clicked 2')
  }, []) // Empty deps = never changes
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>Increment Count</button>
      <button onClick={() => setOther(other + 1)}>Increment Other</button>
      
      {/* This will re-render on every parent render */}
      <ChildComponent onClick={handleClick1} name="Without useCallback" />
      
      {/* This won't re-render unless handleClick2 changes */}
      <ChildComponent onClick={handleClick2} name="With useCallback" />
    </div>
  )
}
`;

// SOLUTION 7: useRef
const Solution7 = `
import { useRef, useEffect, useState } from 'react'

// Focus input on mount
function AutoFocusInput() {
  const inputRef = useRef(null)
  
  useEffect(() => {
    inputRef.current.focus()
  }, [])
  
  return <input ref={inputRef} />
}

// Store previous value
function usePrevious(value) {
  const ref = useRef()
  
  useEffect(() => {
    ref.current = value
  }, [value])
  
  return ref.current
}

function Counter() {
  const [count, setCount] = useState(0)
  const prevCount = usePrevious(count)
  
  return (
    <div>
      <p>Current: {count}, Previous: {prevCount}</p>
      <button onClick={() => setCount(count + 1)}>+</button>
    </div>
  )
}

// Interval without re-renders
function Timer() {
  const [count, setCount] = useState(0)
  const intervalRef = useRef()
  
  const start = () => {
    if (intervalRef.current) return
    intervalRef.current = setInterval(() => {
      setCount(c => c + 1)
    }, 1000)
  }
  
  const stop = () => {
    clearInterval(intervalRef.current)
    intervalRef.current = null
  }
  
  useEffect(() => {
    return () => clearInterval(intervalRef.current)
  }, [])
  
  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={start}>Start</button>
      <button onClick={stop}>Stop</button>
    </div>
  )
}
`;

// SOLUTION 8: Custom Hooks
const Solution8 = `
import { useState, useEffect, useCallback } from 'react'

// useLocalStorage
function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    const saved = localStorage.getItem(key)
    return saved ? JSON.parse(saved) : initialValue
  })
  
  useEffect(() => {
    localStorage.setItem(key, JSON.stringify(value))
  }, [key, value])
  
  return [value, setValue]
}

// useFetch
function useFetch(url) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  
  useEffect(() => {
    setLoading(true)
    fetch(url)
      .then(res => res.json())
      .then(data => {
        setData(data)
        setLoading(false)
      })
      .catch(err => {
        setError(err)
        setLoading(false)
      })
  }, [url])
  
  return { data, loading, error }
}

// useDebounce
function useDebounce(value, delay) {
  const [debouncedValue, setDebouncedValue] = useState(value)
  
  useEffect(() => {
    const timer = setTimeout(() => {
      setDebouncedValue(value)
    }, delay)
    
    return () => clearTimeout(timer)
  }, [value, delay])
  
  return debouncedValue
}

// useWindowSize
function useWindowSize() {
  const [size, setSize] = useState({
    width: window.innerWidth,
    height: window.innerHeight
  })
  
  useEffect(() => {
    const handleResize = () => {
      setSize({
        width: window.innerWidth,
        height: window.innerHeight
      })
    }
    
    window.addEventListener('resize', handleResize)
    return () => window.removeEventListener('resize', handleResize)
  }, [])
  
  return size
}

// Usage
function App() {
  const [name, setName] = useLocalStorage('name', '')
  const { data, loading } = useFetch('https://api.example.com/data')
  const [search, setSearch] = useState('')
  const debouncedSearch = useDebounce(search, 500)
  const { width, height } = useWindowSize()
  
  return (
    <div>
      <input value={name} onChange={(e) => setName(e.target.value)} />
      <p>Window: {width} x {height}</p>
    </div>
  )
}
`;

/**
 * KEY CONCEPTS SUMMARY
 * ====================
 * 
 * 1. useState:
 *    - State management
 *    - Triggers re-renders
 *    - Functional updates
 * 
 * 2. useEffect:
 *    - Side effects
 *    - Dependency array
 *    - Cleanup functions
 * 
 * 3. useContext:
 *    - Global state
 *    - Avoid prop drilling
 *    - Provider pattern
 * 
 * 4. useReducer:
 *    - Complex state logic
 *    - Predictable updates
 *    - Action-based
 * 
 * 5. useMemo:
 *    - Memoize values
 *    - Performance optimization
 *    - Expensive calculations
 * 
 * 6. useCallback:
 *    - Memoize functions
 *    - Prevent re-renders
 *    - Referential equality
 * 
 * 7. useRef:
 *    - DOM access
 *    - Persistent values
 *    - No re-renders
 * 
 * 8. Custom Hooks:
 *    - Reusable logic
 *    - Composition
 *    - Naming: use*
 */

export default {
    Solution1,
    Solution2,
    Solution3,
    Solution4,
    Solution5,
    Solution6,
    Solution7,
    Solution8
}
