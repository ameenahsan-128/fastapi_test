# JavaScript Solutions

Reference solutions for JavaScript challenges.

## Solution 01: Array Methods

```javascript
// Task 1: Double all numbers
function doubleNumbers(arr) {
    return arr.map(num => num * 2);
}

// Task 2: Filter even numbers
function filterEven(arr) {
    return arr.filter(num => num % 2 === 0);
}

// Task 3: Sum all numbers
function sumAll(arr) {
    return arr.reduce((sum, num) => sum + num, 0);
}

// Task 4: Find max value
function findMax(arr) {
    return Math.max(...arr);
}

// Task 5: Remove duplicates
function removeDuplicates(arr) {
    return [...new Set(arr)];
}

// Tests
console.log(doubleNumbers([1, 2, 3, 4])); // [2, 4, 6, 8]
console.log(filterEven([1, 2, 3, 4, 5, 6])); // [2, 4, 6]
console.log(sumAll([1, 2, 3, 4])); // 10
console.log(findMax([3, 7, 2, 9, 1])); // 9
console.log(removeDuplicates([1, 2, 2, 3, 1])); // [1, 2, 3]
```

## Solution 02: DOM Manipulation

```javascript
// Task 1: Change text content
function changeText(selector, newText) {
    const element = document.querySelector(selector);
    if (element) {
        element.textContent = newText;
    }
}

// Task 2: Add class to element
function addClass(selector, className) {
    const element = document.querySelector(selector);
    if (element) {
        element.classList.add(className);
    }
}

// Task 3: Create and append element
function addListItem(listSelector, text) {
    const list = document.querySelector(listSelector);
    const li = document.createElement('li');
    li.textContent = text;
    list.appendChild(li);
}

// Task 4: Event listener
function setupClickHandler(selector, callback) {
    const element = document.querySelector(selector);
    if (element) {
        element.addEventListener('click', callback);
    }
}
```

## Solution 03: Async/Await

```javascript
// Task 1: Fetch data from API
async function fetchUserData(userId) {
    try {
        const response = await fetch(`https://api.example.com/users/${userId}`);
        if (!response.ok) {
            throw new Error('Failed to fetch user');
        }
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error:', error);
        return null;
    }
}

// Task 2: Multiple API calls
async function fetchMultipleUsers(userIds) {
    const promises = userIds.map(id => fetchUserData(id));
    const users = await Promise.all(promises);
    return users.filter(user => user !== null);
}

// Task 3: Sequential API calls
async function fetchUserAndPosts(userId) {
    const user = await fetchUserData(userId);
    if (!user) return null;
    
    const posts = await fetch(`https://api.example.com/users/${userId}/posts`)
        .then(res => res.json());
    
    return { user, posts };
}
```

See individual solution files for more examples.
