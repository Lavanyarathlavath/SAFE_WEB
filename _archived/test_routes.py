from app import app

print("Registered routes:")
for rule in app.url_map.iter_rules():
    if 'statistical' in str(rule):
        print(f"  {rule}")
