import java.io.File;                             // the class File

public class FileInfo {                          // the program
    public static void main(String[] args) {     // start
        File f = new File("prices.txt");         // a file NAME; nothing is opened
        System.out.println(f.exists());          // does it exist on the disk?
        System.out.println(f.getName() + ": " + f.length() + " bytes");  // name and size
        System.out.println(f.isFile() + " " + f.isDirectory());  // file? folder?
        System.out.println(f.canRead());         // am I allowed to read?
        File missing = new File("nothing.txt");  // we are allowed to write a wrong name
        System.out.println(missing.exists() + " " + missing.length());  // missing: false and 0
    }                                            // end of main
}                                                // end of class FileInfo
