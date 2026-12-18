# ATH Skill List

Gudang skill ATH untuk Muse. Satu repo untuk semua skill.

- `daftar-skill.json` adalah indeksnya: nama skill, sumbernya, versi,
  status wajib atau optional, dan catatan pemasangan.
- Skill buatan sendiri ada di folder `skills/<nama-skill>/`, lengkap
  dengan SKILL.md dan skrip pendukungnya.
- Skill dari GitHub orang lain cukup ditulis link-nya di daftar,
  tidak disalin ke repo ini.

Cara pasang di Muse baru: kirim link repo ini dan sebut nama skill
yang mau dipasang. Muse membaca `daftar-skill.json`, membuka folder
skill-nya, lalu mengikuti SKILL.md di dalamnya. Tidak perlu upload zip.

Cara update: ubah file skill di foldernya, naikkan versi di
`daftar-skill.json`, lalu commit. Muse yang sudah terpasang cukup
disuruh cek update skill dari repo ini.

Repo ini publik supaya Muse baru bisa membaca tanpa login. Isinya
hanya skill dan daftar link, tidak ada kata sandi, token, atau data
rahasia. Skill berlisensi khusus atau sensitif tidak dimasukkan ke
repo ini.
