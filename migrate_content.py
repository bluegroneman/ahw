import sqlite3
import uuid
import datetime
import os
import re

DB_PATH = 'ghost-server/content/data/ghost-local.db'
AUTHOR_ID = '6a8461efef2a7a32e72fd8a3'
STORIES_TAG_ID = '6a8461efef2a7a32e72fd8b7'

def generate_id():
    return uuid.uuid4().hex[:24]

def parse_markdown(content):
    # Very simple markdown to HTML converter
    # Handle headings
    content = re.sub(r'^### (.*)$', r'<h3>\1</h3>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.*)$', r'<h2>\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^# (.*)$', r'<h1>\1</h1>', content, flags=re.MULTILINE)
    
    # Handle links
    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', content)
    
    # Handle paragraphs (simple)
    paragraphs = content.split('\n\n')
    html_paragraphs = []
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        if p.startswith('<h'):
            html_paragraphs.append(p)
        else:
            html_paragraphs.append(f'<p>{p}</p>')
    
    return ''.join(html_paragraphs)

def extract_frontmatter(file_path):
    with open(file_path, 'r') as f:
        content = f.read()
    
    match = re.search(r'^---\n(.*?)\n---\n(.*)', content, re.DOTALL)
    if not match:
        return {}, content
    
    fm_text = match.group(1)
    body = match.group(2)
    
    fm = {}
    for line in fm_text.split('\n'):
        if ':' in line:
            key, val = line.split(':', 1)
            fm[key.strip()] = val.strip().strip('"').strip("'")
            
    return fm, body

def migrate():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create Stories tag if it doesn't exist
    cursor.execute("INSERT OR IGNORE INTO tags (id, name, slug, visibility, created_at, updated_at) VALUES (?, 'Stories', 'stories', 'public', datetime('now'), datetime('now'))", (STORIES_TAG_ID,))

    # Migration for Pages
    pages_dir = 'src/content/pages'
    for filename in os.listdir(pages_dir):
        if filename.endswith('.md'):
            slug = filename.lower().replace('.md', '')
            fm, body = extract_frontmatter(os.path.join(pages_dir, filename))
            
            title = fm.get('title', slug.capitalize())
            subTitle = fm.get('subTitle', '')
            imgSrc = fm.get('imgSrc', '')
            
            # Fix metadata for donate page if it's incorrect in the markdown
            if slug == 'donate':
                title = 'Ways to Give'
                subTitle = 'Lend a helping hand'
            
            html = parse_markdown(body)
            
            # Check if page already exists
            cursor.execute("SELECT id FROM posts WHERE slug = ? AND type = 'page'", (slug,))
            row = cursor.fetchone()
            
            now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            if row:
                post_id = row[0]
                cursor.execute("""
                    UPDATE posts SET 
                        title = ?, html = ?, feature_image = ?, custom_excerpt = ?, updated_at = ?
                    WHERE id = ?
                """, (title, html, imgSrc, subTitle, now, post_id))
                print(f"Updated page: {title}")
            else:
                post_id = generate_id()
                post_uuid = str(uuid.uuid4())
                cursor.execute("""
                    INSERT INTO posts (id, uuid, title, slug, html, feature_image, custom_excerpt, type, status, created_at, updated_at, published_at, published_by, visibility, email_recipient_filter)
                    VALUES (?, ?, ?, ?, ?, ?, ?, 'page', 'published', ?, ?, ?, ?, 'public', 'all')
                """, (post_id, post_uuid, title, slug, html, imgSrc, subTitle, now, now, now, AUTHOR_ID))
                
                # Link author
                cursor.execute("INSERT INTO posts_authors (id, post_id, author_id, sort_order) VALUES (?, ?, ?, 0)", (generate_id(), post_id, AUTHOR_ID))
                print(f"Created page: {title}")

    # Create Stories index page if it doesn't exist
    cursor.execute("SELECT id FROM posts WHERE slug = 'stories' AND type = 'page'")
    if not cursor.fetchone():
        post_id = generate_id()
        post_uuid = str(uuid.uuid4())
        now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        cursor.execute("""
            INSERT INTO posts (id, uuid, title, slug, html, type, status, created_at, updated_at, published_at, published_by, visibility, email_recipient_filter, custom_excerpt)
            VALUES (?, ?, 'Stories', 'stories', '', 'page', 'published', ?, ?, ?, ?, 'public', 'all', 'Read about our organization')
        """, (post_id, post_uuid, now, now, now, AUTHOR_ID))
        cursor.execute("INSERT INTO posts_authors (id, post_id, author_id, sort_order) VALUES (?, ?, ?, 0)", (generate_id(), post_id, AUTHOR_ID))
        print("Created Stories index page")

    # Migration for Stories (Posts)
    stories_dir = 'src/content/stories'
    for filename in os.listdir(stories_dir):
        if filename.endswith('.md') or filename.endswith('.mdx'):
            slug = filename.lower().replace('.mdx', '').replace('.md', '')
            fm, body = extract_frontmatter(os.path.join(stories_dir, filename))
            
            title = fm.get('title', slug.capitalize())
            subTitle = fm.get('subTitle', '')
            imgSrc = fm.get('imgSrc', '')
            
            html = parse_markdown(body)
            
            # Check if post already exists
            cursor.execute("SELECT id FROM posts WHERE slug = ? AND type = 'post'", (slug,))
            row = cursor.fetchone()
            
            now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            if row:
                post_id = row[0]
                cursor.execute("""
                    UPDATE posts SET 
                        title = ?, html = ?, feature_image = ?, custom_excerpt = ?, updated_at = ?
                    WHERE id = ?
                """, (title, html, imgSrc, subTitle, now, post_id))
                print(f"Updated post: {title}")
            else:
                post_id = generate_id()
                post_uuid = str(uuid.uuid4())
                cursor.execute("""
                    INSERT INTO posts (id, uuid, title, slug, html, feature_image, custom_excerpt, type, status, created_at, updated_at, published_at, published_by, visibility, email_recipient_filter)
                    VALUES (?, ?, ?, ?, ?, ?, ?, 'post', 'published', ?, ?, ?, ?, 'public', 'all')
                """, (post_id, post_uuid, title, slug, html, imgSrc, subTitle, now, now, now, AUTHOR_ID))
                
                # Link author
                cursor.execute("INSERT INTO posts_authors (id, post_id, author_id, sort_order) VALUES (?, ?, ?, 0)", (generate_id(), post_id, AUTHOR_ID))
                
                # Link tag
                cursor.execute("INSERT INTO posts_tags (id, post_id, tag_id, sort_order) VALUES (?, ?, ?, 0)", (generate_id(), post_id, STORIES_TAG_ID))
                
                print(f"Created post: {title}")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    migrate()
