from supabase_client import supabase

response = supabase.table("ponds").select("*").execute()

print(response.data)