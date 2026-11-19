
import java.io.IOException;             // Handles input/output errors.
import java.net.URI;                    // Represents a Uniform Resource Identifier (URI).
import java.net.http.HttpClient;        // Sends HTTP requests and receives responses.
import java.net.http.HttpRequest;       // Represents an HTTP request.
import java.net.http.HttpResponse;      // Represents the server's HTTP response.
import java.time.Duration;              // Represents a length of time (e.g. 10 seconds).

public class HttpJava {

    public static void main(String[] args)
        throws IOException, InterruptedException {

        /*
         * STEP 1: CREATE AN HTTP CLIENT
         *
         * HttpClient is responsible for communicating
         * with remote servers over HTTP or HTTPS.
         *
         * Think of it as the communication device
         * used by our Java application.
         */
        HttpClient client = HttpClient.newHttpClient();


        /*
         * STEP 2: BUILD AN HTTP REQUEST
         *
         * HttpRequest.newBuilder() creates a request builder.
         * We configure the request before sending it.
         */
        HttpRequest request = HttpRequest.newBuilder()

            // The destination server (our website).
            .uri(URI.create("https://narropilafricansafaris.com/"))

            // Maximum time allowed for this request.
            .timeout(Duration.ofSeconds(10))

            // Select the HTTP GET method.
            // GET requests retrieve information from a server.
            .GET()

            // Finalize the request configuration.
            .build();


        /*
         * STEP 3: SEND THE REQUEST
         *
         * client.send() sends the request to the server.
         *
         * BodyHandlers.ofString() tells Java to read
         * the response body as a String.
         *
         * This is a synchronous request:
         * Java waits until the server responds.
         */
        HttpResponse<String> response =
            client.send(
                request,
                HttpResponse.BodyHandlers.ofString()
            );


        /*
         * STEP 4: PROCESS THE RESPONSE
         *
         * The server returns an HTTP response containing:
         * - Status code
         * - Headers
         * - Response body
         */

        // Display the HTTP status code.
        System.out.println("Status: " + response.statusCode());
        
        // Display the response body (HTML in this example).
        System.out.println("Body: " + response.body());

    }
}
