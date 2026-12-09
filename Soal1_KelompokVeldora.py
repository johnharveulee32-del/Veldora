import os

DATA_FILE = "students_data.txt"

DEFAULT_STUDENTS = [
    ["2531001", "Andi", 80.0, 75.0, 88.0, 14],
    ["2531002", "Siti", 90.0, 85.0, 92.0, 13],
    ["2531003", "Budi", 70.0, 60.0, 55.0, 12],
    ["2531004", "Rina", 85.0, 78.0, 80.0, 9],
    ["2531005", "Dewi", 60.0, 50.0, 40.0, 14],
    ["2531006", "Yoga", 75.0, 82.0, 70.0, 11],
]

students = []
grade_names = ["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"]
grade_limits = [85, 80, 75, 70, 65, 60, 55, 45, 0]
grade_count = [0] * len(grade_names)


# 1. Function memuat data dari file .txt
def load_students_from_file(filename):
    loaded_list = []
    if not os.path.exists(filename):
        for item in DEFAULT_STUDENTS:
            loaded_list.append(list(item))
        save_students_to_file(filename, loaded_list)
        return loaded_list

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if not clean_line:
                continue
            parts = clean_line.split("|")
            if len(parts) == 6:
                npm = parts[0]
                name = parts[1]
                assignment = float(parts[2])
                midterm = float(parts[3])
                final_exam = float(parts[4])
                attendance = int(parts[5])
                loaded_list.append(
                    [npm, name, assignment, midterm, final_exam, attendance]
                )
    return loaded_list


# 2. Function menyimpan data ke file .txt
def save_students_to_file(filename, student_list):
    with open(filename, "w", encoding="utf-8") as file:
        for s in student_list:
            row = f"{s[0]}|{s[1]}|{s[2]}|{s[3]}|{s[4]}|{s[5]}\n"
            file.write(row)


# 3. Function validasi input angka yang dipakai berulang
def get_valid_number(prompt, min_val, max_val, is_int=False):
    while True:
        user_input = input(prompt).strip()
        try:
            value = int(user_input) if is_int else float(user_input)
            if min_val <= value <= max_val:
                return value
            else:
                print(
                    f"[Error] Input harus berada di antara {min_val} dan {max_val}."
                )
        except ValueError:
            print("[Error] Input tidak valid! Harap masukkan angka.")


# 4. Function validasi input NPM baru
def get_valid_new_npm(student_list):
    while True:
        npm = input("Masukkan NPM (7 digit angka): ").strip()
        if not (npm.isdigit() and len(npm) == 7):
            print("[Error] NPM harus terdiri dari tepat 7 digit angka!")
            continue

        if find_student(student_list, npm) is not None:
            print("[Error] NPM sudah terdaftar! Gunakan NPM lain.")
            continue

        return npm


# 5. Function validasi teks tidak kosong
def get_non_empty_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("[Error] Input tidak boleh kosong!")


# 6. Function mencari mahasiswa berdasarkan NPM eksak
def find_student(student_list, target_npm):
    for student in student_list:
        if student[0] == target_npm:
            return student
    return None


# 7. Function menghitung nilai akhir
def calculate_final_score(assignment, midterm, final_exam):
    score = (0.20 * assignment) + (0.30 * midterm) + (0.50 * final_exam)
    return round(score, 2)


# 8. Function menentukan huruf mutu dengan pengecekan kehadiran lebih dulu
def determine_grade(final_score, attendance):
    if attendance < 11:
        return "E (kehadiran)"

    for i in range(len(grade_names)):
        if final_score >= grade_limits[i]:
            return grade_names[i]
    return "E"


# 9. Function menentukan status kelulusan
def determine_status(grade):
    if grade == "E (kehadiran)":
        return "TIDAK LULUS"
    elif grade in ["A", "A-", "B+", "B", "B-", "C+", "C"]:
        return "LULUS"
    else:
        return "TIDAK LULUS"


# 10. Function menampilkan menu utama
def show_menu():
    print("\n" + "=" * 48)
    print("   SISTEM PENGOLAHAN NILAI MAHASISWA")
    print("=" * 48)
    print("1. Lihat daftar nilai")
    print("2. Tambah mahasiswa")
    print("3. Ubah nilai mahasiswa")
    print("4. Cari mahasiswa")
    print("5. Statistik kelas")
    print("6. Peringkat 3 besar")
    print("7. Hapus mahasiswa")
    print("0. Keluar")
    print("=" * 48)


# 11. Function menampilkan tabel daftar nilai mahasiswa
def display_student_table(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong.")
        return

    print("\n" + "-" * 86)
    print(
        f"{'NPM':<9} {'Nama':<14} {'Tugas':>6} {'UTS':>6} {'UAS':>6} {'Hadir':>6} {'NA':>7} {'Huruf':<14} {'Ket':<12}"
    )
    print("-" * 86)

    for s in student_list:
        na = calculate_final_score(s[2], s[3], s[4])
        grade = determine_grade(na, s[5])
        status = determine_status(grade)
        print(
            f"{s[0]:<9} {s[1]:<14} {s[2]:>6.0f} {s[3]:>6.0f} {s[4]:>6.0f} {s[5]:>6} {na:>7.2f} {grade:<14} {status:<12}"
        )
    print("-" * 86)


# 12. Function menambah data mahasiswa baru dan menyimpannya ke file
def add_student(student_list):
    print("\n--- TAMBAH MAHASISWA BARU ---")
    npm = get_valid_new_npm(student_list)
    name = get_non_empty_text("Masukkan Nama Mahasiswa: ")
    assignment = get_valid_number("Masukkan Nilai Tugas (0-100): ", 0, 100)
    midterm = get_valid_number("Masukkan Nilai UTS (0-100)  : ", 0, 100)
    final_exam = get_valid_number("Masukkan Nilai UAS (0-100)  : ", 0, 100)
    attendance = get_valid_number(
        "Masukkan Kehadiran (0-14)   : ", 0, 14, is_int=True
    )

    student_list.append([npm, name, assignment, midterm, final_exam, attendance])
    save_students_to_file(DATA_FILE, student_list)
    print(
        f"[Sukses] Data mahasiswa {name} ({npm}) berhasil ditambahkan dan disimpan!"
    )


# 13. Function mengubah komponen nilai mahasiswa dan menyimpannya ke file
def update_student_score(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong.")
        return

    print("\n--- UBAH NILAI MAHASISWA ---")
    npm = input("Masukkan NPM mahasiswa yang akan diubah: ").strip()
    student = find_student(student_list, npm)

    if student is None:
        print(f"[Error] Mahasiswa dengan NPM '{npm}' tidak ditemukan.")
        return

    print(f"Data ditemukan: {student[1]} (NPM: {student[0]})")
    print("Pilih komponen yang ingin diubah:")
    print("1. Tugas")
    print("2. UTS")
    print("3. UAS")
    print("4. Kehadiran")

    choice = get_valid_number("Pilihan komponen (1-4): ", 1, 4, is_int=True)

    if choice == 1:
        student[2] = get_valid_number("Masukkan Nilai Tugas baru (0-100): ", 0, 100)
    elif choice == 2:
        student[3] = get_valid_number("Masukkan Nilai UTS baru (0-100)  : ", 0, 100)
    elif choice == 3:
        student[4] = get_valid_number("Masukkan Nilai UAS baru (0-100)  : ", 0, 100)
    elif choice == 4:
        student[5] = get_valid_number(
            "Masukkan Kehadiran baru (0-14)   : ", 0, 14, is_int=True
        )

    save_students_to_file(DATA_FILE, student_list)
    print(f"[Sukses] Nilai untuk {student[1]} berhasil diperbarui dan disimpan!")


# 14. Function mencari mahasiswa berdasarkan NPM atau potongan nama
def search_student(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong.")
        return

    print("\n--- CARI MAHASISWA ---")
    keyword = get_non_empty_text("Masukkan NPM atau kata kunci nama: ").lower()
    matches = []

    for student in student_list:
        if keyword in student[0].lower() or keyword in student[1].lower():
            matches.append(student)

    if not matches:
        print(
            f"[Info] Tidak ditemukan mahasiswa dengan kata kunci '{keyword}'."
        )
    else:
        print(f"\nDitemukan {len(matches)} hasil pencarian:")
        display_student_table(matches)


# 15. Function menampilkan statistik kelas
def show_statistics(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong, statistik tidak dapat dihitung.")
        return

    for i in range(len(grade_count)):
        grade_count[i] = 0

    total_students = len(student_list)
    total_score = 0.0
    highest_score = -1.0
    lowest_score = 101.0
    highest_name = ""
    lowest_name = ""
    passed_count = 0
    failed_count = 0

    for s in student_list:
        na = calculate_final_score(s[2], s[3], s[4])
        grade = determine_grade(na, s[5])
        status = determine_status(grade)

        total_score += na

        if na > highest_score:
            highest_score = na
            highest_name = s[1]

        if na < lowest_score:
            lowest_score = na
            lowest_name = s[1]

        if status == "LULUS":
            passed_count += 1
        else:
            failed_count += 1

        base_grade = "E" if grade == "E (kehadiran)" else grade
        for idx in range(len(grade_names)):
            if grade_names[idx] == base_grade:
                grade_count[idx] += 1
                break

    average_score = total_score / total_students

    dist_parts = []
    for i in range(len(grade_names)):
        if grade_count[i] > 0:
            dist_parts.append(f"{grade_names[i]}={grade_count[i]}")

    print("\n--- STATISTIK KELAS ---")
    print(f"Jumlah mahasiswa : {total_students}")
    print(f"Rata-rata kelas  : {average_score:.2f}")
    print(f"Tertinggi        : {highest_name} ({highest_score:.2f})")
    print(f"Terendah         : {lowest_name} ({lowest_score:.2f})")
    print(f"Lulus            : {passed_count}")
    print(f"Tidak lulus      : {failed_count}")
    print(f"Distribusi       : {' '.join(dist_parts)}")


# 16. Function menampilkan peringkat 3 besar tanpa sort() atau sorted()
def show_top_three(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong.")
        return

    eligible_students = []
    for s in student_list:
        na = calculate_final_score(s[2], s[3], s[4])
        grade = determine_grade(na, s[5])
        if grade == "E (kehadiran)":
            continue
        eligible_students.append([s[0], s[1], na])

    if not eligible_students:
        print("\n[Info] Tidak ada mahasiswa yang memenuhi syarat kehadiran untuk peringkat.")
        return

    print("\n--- PERINGKAT 3 BESAR ---")
    used_indices = []
    limit = 3 if len(eligible_students) >= 3 else len(eligible_students)

    for rank in range(1, limit + 1):
        best_idx = -1
        best_score = -1.0

        for i in range(len(eligible_students)):
            if i in used_indices:
                continue
            if eligible_students[i][2] > best_score:
                best_score = eligible_students[i][2]
                best_idx = i

        if best_idx != -1:
            used_indices.append(best_idx)
            winner = eligible_students[best_idx]
            print(f"{rank}. {winner[1]:<12} {winner[2]:.2f}")


# 17. Function fitur tambahan: hapus data mahasiswa berdasarkan NPM
def delete_student(student_list):
    if not student_list:
        print("\n[Info] Data mahasiswa masih kosong.")
        return

    print("\n--- HAPUS MAHASISWA ---")
    npm = input("Masukkan NPM mahasiswa yang akan dihapus: ").strip()
    student = find_student(student_list, npm)

    if student is None:
        print(f"[Error] Mahasiswa dengan NPM '{npm}' tidak ditemukan.")
        return

    confirm = input(
        f"Yakin ingin menghapus {student[1]} ({student[0]})? (y/n): "
    ).strip().lower()
    if confirm == "y":
        student_list.remove(student)
        save_students_to_file(DATA_FILE, student_list)
        print(f"[Sukses] Data mahasiswa {student[1]} ({npm}) telah dihapus.")
    else:
        print("[Info] Penghapusan dibatalkan.")


# 18. Function utama program
def main():
    global students
    students = load_students_from_file(DATA_FILE)

    while True:
        show_menu()
        menu_choice = get_valid_number("Pilih menu (0-7): ", 0, 7, is_int=True)

        if menu_choice == 1:
            display_student_table(students)
        elif menu_choice == 2:
            add_student(students)
        elif menu_choice == 3:
            update_student_score(students)
        elif menu_choice == 4:
            search_student(students)
        elif menu_choice == 5:
            show_statistics(students)
        elif menu_choice == 6:
            show_top_three(students)
        elif menu_choice == 7:
            delete_student(students)
        elif menu_choice == 0:
            save_students_to_file(DATA_FILE, students)
            print("Data tersimpan. Terima kasih! Program selesai.")
            break


if __name__ == "__main__":
    main()