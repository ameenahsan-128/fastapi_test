# HTML & CSS Solutions

Reference solutions for HTML/CSS challenges.

## Solution 01: Semantic HTML

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Blog Post - Semantic HTML</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        header { background: #333; color: white; padding: 20px; }
        nav { background: #444; padding: 10px; }
        nav a { color: white; margin-right: 15px; text-decoration: none; }
        main { padding: 20px 0; }
        article { margin-bottom: 30px; }
        aside { background: #f4f4f4; padding: 15px; margin: 20px 0; }
        footer { background: #333; color: white; padding: 20px; text-align: center; }
    </style>
</head>
<body>
    <header>
        <h1>My Tech Blog</h1>
        <p>Exploring web development</p>
    </header>
    
    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#contact">Contact</a>
    </nav>
    
    <main>
        <article>
            <h2>Understanding Semantic HTML</h2>
            <p>Published on <time datetime="2025-12-19">December 19, 2025</time></p>
            <p>Semantic HTML uses meaningful tags that describe content...</p>
        </article>
        
        <aside>
            <h3>Related Posts</h3>
            <ul>
                <li><a href="#">CSS Grid Layout</a></li>
                <li><a href="#">Flexbox Guide</a></li>
            </ul>
        </aside>
    </main>
    
    <footer>
        <p>&copy; 2025 My Tech Blog. All rights reserved.</p>
    </footer>
</body>
</html>
```

## Solution 02: Flexbox Layout

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Flexbox Navigation</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        .navbar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: #2c3e50;
            padding: 1rem 2rem;
        }
        
        .logo { color: white; font-size: 1.5rem; font-weight: bold; }
        
        .nav-links {
            display: flex;
            list-style: none;
            gap: 2rem;
        }
        
        .nav-links a {
            color: white;
            text-decoration: none;
            transition: color 0.3s;
        }
        
        .nav-links a:hover { color: #3498db; }
        
        @media (max-width: 768px) {
            .navbar { flex-direction: column; gap: 1rem; }
            .nav-links { flex-direction: column; gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="logo">MyBrand</div>
        <ul class="nav-links">
            <li><a href="#home">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#services">Services</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
    </nav>
</body>
</html>
```

See individual solution files for more examples.
