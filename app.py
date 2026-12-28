from flask import Flask, flash, render_template, request, url_for, redirect
from flask_mysqldb import MySQL
import os
from werkzeug.utils import secure_filename

# Initializations
app = Flask(__name__)
app.secret_key = 'rahasia'

# Konfigurasi folder upload
UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'images')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Konfigurasi MySQL
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root123'
app.config['MYSQL_DB'] = 'lost&found'

mysql = MySQL(app)


# ROUTES

@app.route('/')
def index():
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT id, item_name, category, description,
               item_type, person_name, location, image, created_at
        FROM items
        ORDER BY created_at DESC
    """)

    data = cur.fetchall()
    cur.close()

    return render_template('home.html', barang=data)


# READ: Menampilkan data barang
@app.route('/barang')
def data_barang():
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT id, item_name, category, description,
               item_type, person_name, location, image, created_at
        FROM items
    """)

    data = cur.fetchall()
    cur.close()

    return render_template('barang/data-barang.html', barang=data)


# CREATE: Halaman tambah barang
@app.route('/barang/tambah', methods=['GET'])
def tambah_barang():
    return render_template('barang/tambah-barang.html')


# CREATE: Menyimpan data barang
@app.route('/barang/insert', methods=['POST'])
def add_barang():

    nama_barang = request.form['nama_barang']
    nama_orang = request.form['nama_orang']
    kategori = request.form['kategori']
    lokasi = request.form['lokasi']
    deskripsi = request.form['deskripsi']
    jenis = request.form['jenis']

    # Mengambil gambar
    gambar = request.files.get('gambar')

    if not gambar or gambar.filename == '':
        flash('Gambar barang wajib diunggah!')
        return redirect(url_for('tambah_barang'))

    # Menyimpan gambar
    filename = secure_filename(gambar.filename)

    gambar.save(
        os.path.join(app.config['UPLOAD_FOLDER'], filename)
    )

    # Insert ke database
    cur = mysql.connection.cursor()

    cur.execute("""
        INSERT INTO items
        (item_name, person_name, category, location,
         description, image, item_type)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        nama_barang,
        nama_orang,
        kategori,
        lokasi,
        deskripsi,
        filename,
        jenis
    ))

    mysql.connection.commit()
    cur.close()

    flash('Data barang berhasil ditambahkan!')

    return redirect(url_for('data_barang'))

# Ambil satu data untuk form edit
@app.route('/barang/ubah/<int:id>', methods=['GET'])
def get_barang(id):
    cur = mysql.connection.cursor()
    cur.execute("""
                SELECT id, item_name, category, description,
                item_type, person_name, location, image FROM items WHERE id = %s
                """, (id,))
    data = cur.fetchone()
    cur.close()
    if not data:
        flash('Data barang tidak ditemukan!')
        return redirect(url_for('data_barang'))
    return render_template('barang/ubah-barang.html', barang=data)

#program update barang
@app.route('/barang/edit/<int:id>', methods=['POST'])
def  update_barang(id):
    nama_barang = request.form['nama_barang']
    nama_orang = request.form['nama_orang']
    kategori = request.form['kategori']
    lokasi = request.form['lokasi']
    deskripsi = request.form['deskripsi']
    jenis = request.form['jenis']

    # Mengambil gambar
    gambar = request.files.get('gambar')

    cur = mysql.connection.cursor()

    if gambar and gambar.filename != '':
        # Menyimpan gambar baru
        filename = secure_filename(gambar.filename)
        gambar.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

        # Update data barang beserta gambar
        cur.execute("""
            UPDATE items
            SET item_name=%s, person_name=%s, category=%s,
                location=%s, description=%s, image=%s, item_type=%s
            WHERE id=%s
        """, (nama_barang, nama_orang, kategori, lokasi,
              deskripsi, filename, jenis, id))
    else:
        # Update data barang tanpa mengubah gambar
        cur.execute("""
            UPDATE items
            SET item_name=%s, person_name=%s, category=%s,
                location=%s, description=%s, item_type=%s
            WHERE id=%s
        """, (nama_barang, nama_orang, kategori, lokasi,
              deskripsi, jenis, id))

    mysql.connection.commit()
    cur.close()

    flash('Data barang berhasil diperbarui!')

    return redirect(url_for('data_barang'))

#program delete barang
@app.route('/barang/hapus/<int:id>', methods=['POST', 'GET'])
def hapus_barang(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM items WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()
    flash('Data Barang Berhasil dihapus!')
    return redirect(url_for('data_barang'))

# Starting the app
if __name__ == "__main__":
    app.run(port=9999, debug=True)
