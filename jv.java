import java.nio.file.*;
import java.io.IOException;
import java.util.*;
import com.google.gson.*;
import java.util.Scanner;

class Helper {
	static Scanner scanner = new Scanner(System.in);
	static String input(String pesan) {
		System.out.print(pesan);
		return scanner.nextLine();
	}
	
	static void print(Object teks) {
		System.out.println(teks);
	}
	
	static boolean exists(String teks) {
		return Files.exists(Paths.get(teks));
	}
	
	static String join(String induk, String anak) {
		return Paths.get(induk, anak).toString();
	}

	static Object read(String tipe, String path) {
		tipe = tipe.toLowerCase(Locale.ROOT);
		Object data = null;
		try {
			if (tipe.equals("r")) {
				data = Files.readString(Paths.get(path));
			} else if (tipe.equals("rb")) {
				data = Files.readAllBytes(Paths.get(path));
			}
			if (data != null && !(data instanceof byte[])) {
				if (path.toLowerCase(Locale.ROOT).endsWith(".json")) {
					return new Gson().fromJson((String) data, Object.class);
				}
			}
		} catch (IOException e) {
			print(e);
		}
		return data;	
	}
	
	static void write(String path, Object data) {
	    try {
	        String t = new GsonBuilder()
	        	.setPrettyPrinting()
	        	.create()
	        	.toJson(data);
	        Files.writeString(Paths.get(path), t);
	    } catch (IOException e) {
	        print(e.toString());
	    }
	}
}

public class jv {
	static String mainPath = "/storage/emulated/0/proyekku/PROYEK_GABUT";
	static String folderUtama = "Data";
	static String path = Helper.join(mainPath, folderUtama);
	static String pathSimpan = Helper.join(path, "Identitas siswa.json");
		
	static void setupFolder() throws IOException {
		Files.createDirectories(Paths.get(mainPath, folderUtama));
		Helper.print("Folder berhasil dibuat");
	}
	
	static void buatObj() {
		Map<String, Object> data = new HashMap<>();
		String nama = Helper.input("Masukkan nama: ");
		String kelas = Helper.input("Masukkan kelas: ");
		String nilai = Helper.input("Masukkan nilai: ");
		
		data.put("nama", nama);
		data.put("kelas", kelas);
		data.put("nilai", Double.parseDouble(nilai));
		
		Helper.write(pathSimpan, data);
		Helper.print("Simpan data selesai");
	}
	
	public static void main(String[] args) throws IOException {
		setupFolder();
		Object data = Helper.read("r", pathSimpan);
		Helper.print(data.nama);
	}
}