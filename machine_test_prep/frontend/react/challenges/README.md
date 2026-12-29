# Frontend Practice - React

Practice React fundamentals and hooks.

## Challenges

### Level 1: React Basics (20 min each)

1. **Components & Props**
   - Create functional components
   - Pass and use props
   - Component composition

2. **State with useState**
   - Counter component
   - Form inputs
   - Toggle visibility

3. **Lists & Keys**
   - Render lists
   - Map over data
   - Proper key usage

---

### Level 2: Hooks & Effects (25 min each)

4. **useEffect Hook**
   - Fetch data on mount
   - Cleanup functions
   - Dependency arrays

5. **Custom Hooks**
   - useFetch hook
   - useLocalStorage hook
   - useDebounce hook

6. **Context API**
   - Create context
   - Provider and Consumer
   - Global state management

---

### Level 3: Advanced Patterns (30 min each)

7. **React Router**
   - Setup routes
   - Navigation
   - Route parameters

8. **Form Handling**
   - Controlled components
   - Form validation
   - Submit handling

9. **Performance Optimization**
   - useMemo and useCallback
   - React.memo
   - Code splitting

---

## Quick Start

```bash
cd frontend/react/challenges

# Create React app
npx create-react-app challenge-01
cd challenge-01

# Start development server
npm start
```

## Example Component

```jsx
// Challenge 01: Counter Component

import React, { useState } from 'react';

function Counter() {
    const [count, setCount] = useState(0);
    
    return (
        <div>
            <h1>Count: {count}</h1>
            <button onClick={() => setCount(count + 1)}>
                Increment
            </button>
            <button onClick={() => setCount(count - 1)}>
                Decrement
            </button>
            <button onClick={() => setCount(0)}>
                Reset
            </button>
        </div>
    );
}

export default Counter;
```

## Resources

- React Docs: https://react.dev/
- React Tutorial: https://react.dev/learn
- React Hooks: https://react.dev/reference/react
