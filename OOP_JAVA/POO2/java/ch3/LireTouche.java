import java.io.IOException;                             // System.in.read peut échouer

public class LireTouche {                               // le programme
    public static void main(String[] args) throws IOException {  // je préviens
        System.out.print("Tapez o ou n : ");            // la question
        int code = System.in.read();                    // lit UN octet : un nombre
        System.out.println("Nombre : " + code);         // le code de la lettre
        System.out.println("Lettre : " + (char) code);  // (char) : nombre -> lettre
    }                                                   // fin de main
}                                                       // fin de la classe LireTouche
