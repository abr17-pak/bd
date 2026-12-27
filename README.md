# Birthday cake

    
tar -xf birthday-cake.zip
cd birthday-cake
python -m pip install -r requirements.txt
python app.py

Cake: http://127.0.0.1:5000
Edit wishes: http://127.0.0.1:5000/admin (password: cake19)

Before putting it online, set ADMIN_PASSWORD and SECRET_KEY, and turn off debug=True.
