import com.sun.net.httpserver.HttpServer;              // un petit serveur, déjà dans le JDK
import java.net.InetSocketAddress;                     // une adresse et un port
import java.net.URI;                                   // une adresse web
import java.net.http.*;                                // HttpClient, HttpRequest, HttpResponse

public class AppelModele {                             // le programme
    public static void main(String[] args) throws Exception {  // je préviens
        HttpServer serveur = fauxModele();             // notre modèle d'essai, sur ce PC
        // du JSON : un nom et une valeur
        String question = """
            {"question": "Il reste des sacs ?"}
            """;                                       // fin du texte
        int port = serveur.getAddress().getPort();     // la porte du serveur
        URI adresse = URI.create("http://localhost:" + port + "/chat");  // où ?
        HttpRequest demande = HttpRequest.newBuilder(adresse)  // je prépare la demande
                // avec la question
                .POST(HttpRequest.BodyPublishers.ofString(question)).build();
        try (HttpClient client = HttpClient.newHttpClient()) {  // fermé tout seul
            // j'envoie, j'attends
            var reponse = client.send(demande, HttpResponse.BodyHandlers.ofString());
            System.out.println("Code " + reponse.statusCode());  // 200 : tout va bien
            System.out.println(reponse.body());        // le texte reçu
        } finally {                                    // dans tous les cas
            serveur.stop(0);                           // j'arrête le serveur
        }                                              // fin du finally
    }                                                  // fin de main

    static HttpServer fauxModele() throws Exception {  // il répond toujours la même phrase
        // 0 : un port libre
        HttpServer s = HttpServer.create(new InetSocketAddress("localhost", 0), 0);
        s.createContext("/chat", echange -> {          // quand on demande /chat
            byte[] texte = "{\"reponse\": \"Il en reste 4.\"}".getBytes("UTF-8");  // la réponse
            echange.sendResponseHeaders(200, texte.length);  // code et taille
            echange.getResponseBody().write(texte);    // les octets partent
            echange.close();                           // fini
        });                                            // fin de la lambda
        s.start();                                     // le serveur écoute
        return s;                                      // je le rends
    }                                                  // fin de fauxModele
}                                                      // fin de la classe AppelModele
