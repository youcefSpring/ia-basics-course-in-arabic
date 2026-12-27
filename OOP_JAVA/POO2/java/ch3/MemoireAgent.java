//! montre=memoire.txt
import java.io.IOException;                             // problème de disque
import java.nio.file.*;                                 // Path, Files, StandardOpenOption
import java.util.List;                                  // une liste

public class MemoireAgent {                             // le programme
    public static void main(String[] args) throws IOException {  // je préviens
        Memoire lundi = new Memoire(Path.of("memoire.txt"));  // premier jour
        lundi.noter("client", "Je m'appelle Amine");    // on parle
        lundi.noter("assistant", "Bonjour Amine");      // il répond
        Memoire mardi = new Memoire(Path.of("memoire.txt"));  // autre objet, même fichier
        System.out.println(mardi.relire().size() + " messages retrouvés");  // rien n'est perdu
        System.out.println(mardi.chercher("appelle"));  // retrouve une information
    }                                                   // fin de main
}                                                       // fin de la classe MemoireAgent

class Memoire {                                         // la mémoire de l'agent
    private final Path fichier;                         // où elle est rangée

    Memoire(Path fichier) {                             // constructeur
        this.fichier = fichier;                         // garde le chemin
    }                                                   // fin de Memoire

    void noter(String auteur, String texte) throws IOException {  // un message de plus
        // CREATE : crée le fichier s'il manque ; APPEND : ajoute à la fin
        Files.writeString(fichier, auteur + ";" + texte + "\n",
                StandardOpenOption.CREATE, StandardOpenOption.APPEND);  // les deux options
    }                                                   // fin de noter

    List<String> relire() throws IOException {          // toute la mémoire
        return Files.readAllLines(fichier);             // une ligne par message
    }                                                   // fin de relire

    String chercher(String mot) throws IOException {    // le premier message avec ce mot
        // ou « rien »
        return relire().stream().filter(l -> l.contains(mot)).findFirst().orElse("rien");
    }                                                   // fin de chercher
}                                                       // fin de la classe Memoire
