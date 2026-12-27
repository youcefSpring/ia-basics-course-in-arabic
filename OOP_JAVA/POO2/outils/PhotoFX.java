import java.awt.image.BufferedImage;
import java.util.*;
import javafx.application.*;
import javafx.event.*;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.image.*;
import javafx.scene.input.*;
import javafx.scene.transform.*;
import javafx.stage.*;

/** Photographie une fenêtre JavaFX (plateforme sans écran). Mêmes actions que Photo. */
public class PhotoFX extends Application {
    static String[] A;
    public static void main(String[] a) { A = a; launch(a); }
    static void tous(Parent p, List<Node> l) { for (Node n : p.getChildrenUnmodifiable()) { l.add(n); if (n instanceof Parent q) tous(q, l); } }

    @Override public void start(Stage s) throws Exception {
        var k = Class.forName(A[0]).getDeclaredConstructor(); k.setAccessible(true);
        ((Application) k.newInstance()).start(s);
        Scene c = s.getScene(); c.getRoot().applyCss(); c.getRoot().layout();
        var l = new ArrayList<Node>(); tous(c.getRoot(), l);
        for (String x : A[2].split(",")) {
            String[] p = x.split(":"); int n = 0;
            for (Node q : l) {
                if (p[0].equals("clic") && q instanceof ButtonBase b && p[1].replace('_', ' ').equals(b.getText())) { b.fire(); break; }
                if (p[0].equals("texte") && q instanceof TextField t && n++ == Integer.parseInt(p[1])) t.setText(p[2].replace('_', ' '));
                if (p[0].equals("choix") && q instanceof ComboBox<?> b) b.getSelectionModel().select(Integer.parseInt(p[1]));
                if (p[0].equals("souris") && q instanceof Labeled b && p[1].replace('_', ' ').equals(b.getText())) {
                    Event.fireEvent(b, new MouseEvent(MouseEvent.MOUSE_CLICKED, 5, 5, 5, 5, MouseButton.PRIMARY, 1, false, false, false, false, true, false, false, true, false, true, null)); break; }
            }
            if (p[0].equals("touche")) Event.fireEvent(c.getRoot(), new KeyEvent(KeyEvent.KEY_PRESSED, "", "", KeyCode.valueOf(p[1]), false, false, false, false));
        }
        c.getRoot().applyCss(); c.getRoot().layout();
        var o = new SnapshotParameters(); o.setTransform(new Scale(2, 2)); o.setFill(c.getFill());
        WritableImage i = new WritableImage((int) (c.getWidth() * 2), (int) (c.getHeight() * 2));
        i = c.getRoot().snapshot(o, i);
        int w = (int) i.getWidth(), h = (int) i.getHeight();
        var im = new BufferedImage(w + 4, h + 56, BufferedImage.TYPE_INT_RGB);
        Photo.cadre(im.createGraphics(), im, s.getTitle(), 2, 26);
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) im.setRGB(x + 2, y + 52, i.getPixelReader().getArgb(x, y));
        javax.imageio.ImageIO.write(im, "png", new java.io.File(A[1]));
        System.out.flush(); System.exit(0);
    }
}
