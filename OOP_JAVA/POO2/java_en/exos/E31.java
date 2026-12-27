import java.io.*;                                  // all of java.io

public class E31 {                                 // list the big files of a folder
    public static void main(String[] args) {       // start
        File folder = new File("photos");          // the folder
        // a filter on File
        File[] bigFiles = folder.listFiles(f -> f.isFile() && f.length() > 1);
        if (bigFiles == null) {                    // the folder does not exist
            System.out.println("Folder missing");  // I explain
            return;                                // I stop
        }                                          // end of if
        System.out.println(bigFiles.length + " files bigger than 1 byte");  // the number
    }                                              // end of main
}                                                  // end of class E31
