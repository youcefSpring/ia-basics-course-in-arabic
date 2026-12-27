import com.sun.net.httpserver.HttpServer;             // a small server, already in the JDK
import java.net.InetSocketAddress;                    // an address and a port
import java.net.URI;                                  // a web address
import java.net.http.*;                               // HttpClient, HttpRequest, HttpResponse

public class ModelCall {                              // the program
    public static void main(String[] args) throws Exception {  // I warn
        HttpServer server = fakeModel();              // our test model, on this PC
        // JSON: a name and a value
        String question = """
            {"question": "Are there bags left?"}
            """;                                      // end of the text
        int port = server.getAddress().getPort();     // the server's door
        URI address = URI.create("http://localhost:" + port + "/chat");  // where?
        HttpRequest request = HttpRequest.newBuilder(address)  // I prepare the request
                // with the question
                .POST(HttpRequest.BodyPublishers.ofString(question)).build();
        try (HttpClient client = HttpClient.newHttpClient()) {  // closed alone
            // I send, I wait
            var answer = client.send(request, HttpResponse.BodyHandlers.ofString());
            System.out.println("Code " + answer.statusCode());  // 200: all is well
            System.out.println(answer.body());        // the text received
        } finally {                                   // in all cases
            server.stop(0);                           // I stop the server
        }                                             // end of finally
    }                                                 // end of main

    static HttpServer fakeModel() throws Exception {  // it always replies the same sentence
        // 0: a free port
        HttpServer s = HttpServer.create(new InetSocketAddress("localhost", 0), 0);
        s.createContext("/chat", exchange -> {        // when someone asks for /chat
            byte[] text = "{\"answer\": \"4 left.\"}".getBytes("UTF-8");  // the answer
            exchange.sendResponseHeaders(200, text.length);  // code and size
            exchange.getResponseBody().write(text);   // the bytes leave
            exchange.close();                         // finished
        });                                           // end of the lambda
        s.start();                                    // the server listens
        return s;                                     // I return it
    }                                                 // end of fakeModel
}                                                     // end of class ModelCall
