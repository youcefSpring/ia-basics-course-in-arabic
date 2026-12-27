import java.io.File;                                // the class File
import java.io.IOException;                         // the possible error

public class CreateDelete {                         // the program
    public static void main(String[] args) throws IOException {  // createNewFile can fail
        File folder = new File("invoices");         // a folder name
        System.out.println(folder.mkdir());         // creates the folder: true if it worked
        File f = new File(folder, "f1.txt");        // the file f1.txt INSIDE invoices
        System.out.println(f.createNewFile());      // creates an empty file
        System.out.println(f.createNewFile());      // already there: false
        File n = new File(folder, "invoice1.txt");  // the new name
        System.out.println(f.renameTo(n));          // renames
        System.out.println(folder.delete());        // refused: the folder is not empty
        System.out.println(n.delete() + " " + folder.delete());  // the file first
    }                                               // end of main
}                                                   // end of class CreateDelete
