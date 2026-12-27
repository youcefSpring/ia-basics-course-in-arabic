//! nocompile
import java.io.FileReader;                          // pour lire un fichier

public class ControleeOubliee {                     // ce programme est faux exprès
    public static void main(String[] args) {        // départ
        FileReader f = new FileReader("prix.txt");  // le fichier peut manquer !
    }                                               // fin de main
}                                                   // fin de la classe ControleeOubliee
