import java.io.File;                               // the class File
import java.util.Arrays;                           // to sort an array

public class ListFolder {                          // the program
    public static void main(String[] args) {       // start
        File folder = new File("photos");          // a folder
        // its files; null if it is not a folder
        File[] content = folder.listFiles();
        if (content == null) {                     // I always check
            System.out.println("Folder missing");  // I explain
            return;                                // I stop
        }                                          // end of if
        // the disk order is not sure: I sort
        Arrays.sort(content);
        for (File f : content) {                   // each file
            System.out.println(f.getName() + " " + f.length());  // name and size
        }                                          // end of for
    }                                              // end of main
}                                                  // end of class ListFolder
