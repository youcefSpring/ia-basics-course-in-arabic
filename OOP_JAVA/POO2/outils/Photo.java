import java.awt.*;
import java.awt.event.*;
import java.awt.image.BufferedImage;
import java.util.*;
import javax.swing.*;

/** Photographie une fenêtre Swing sans l'afficher. args : classe, image, actions (clic:OK,texte:0:Karim,choix:1). */
public class Photo {
    static void tous(Container c, java.util.List<Component> l) { for (Component x : c.getComponents()) { l.add(x); if (x instanceof Container k) tous(k, l); } }

    public static void main(String[] a) throws Exception {
        SwingUtilities.invokeAndWait(() -> {
            try {
                UIManager.put("defaultFont", new Font("SansSerif", Font.PLAIN, 12));
                var k = Class.forName(a[0]).getDeclaredConstructor(); k.setAccessible(true);
                JFrame f = (JFrame) k.newInstance();
                f.addNotify(); f.validate();
                var l = new ArrayList<Component>(); tous(f.getContentPane(), l);
                if (f.getJMenuBar() != null) tous(f.getJMenuBar(), l);
                for (String s : a[2].split(",")) {
                    String[] p = s.split(":"); int n = 0;
                    for (Component c : l) {
                        if (p[0].equals("clic") && c instanceof AbstractButton b && p[1].replace('_', ' ').equals(b.getText())) { b.doClick(0); break; }
                        if (p[0].equals("texte") && c instanceof JTextField t && n++ == Integer.parseInt(p[1])) t.setText(p[2].replace('_', ' '));
                        if (p[0].equals("choix") && c instanceof JComboBox<?> b) b.setSelectedIndex(Integer.parseInt(p[1]));
                        if (p[0].equals("souris") && c instanceof JPanel q && q.getMouseListeners().length > 0) {
                            for (int id : new int[]{MouseEvent.MOUSE_PRESSED, MouseEvent.MOUSE_RELEASED, MouseEvent.MOUSE_CLICKED})
                                q.dispatchEvent(new MouseEvent(q, id, 0, 0, Integer.parseInt(p[1]), Integer.parseInt(p[2]), 1, false, MouseEvent.BUTTON1));
                            break;
                        }
                    }
                }
                RepaintManager.currentManager(f).validateInvalidComponents(); f.validate();
                JRootPane r = f.getRootPane(); int w = r.getWidth(), h = r.getHeight(), z = 2, t = 26;
                var im = new BufferedImage(w * z + 4, (h + t) * z + 4, BufferedImage.TYPE_INT_RGB);
                Graphics2D g = im.createGraphics();
                cadre(g, im, f.getTitle(), z, t);
                g.translate(2, t * z); g.scale(z, z); r.printAll(g);
                javax.imageio.ImageIO.write(im, "png", new java.io.File(a[1]));
            } catch (Exception e) { throw new RuntimeException(e); }
        });
        System.out.flush(); System.exit(0);
    }

    /** Barre de titre dessinée : la fenêtre n'est jamais affichée, le système n'en met donc pas. */
    static void cadre(Graphics2D g, BufferedImage im, String titre, int z, int t) {
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
        g.setColor(new Color(0x3b3348)); g.fillRect(0, 0, im.getWidth(), im.getHeight());
        g.setColor(Color.WHITE); g.setFont(new Font("SansSerif", Font.BOLD, 12 * z));
        g.drawString(titre == null ? "" : titre, 10 * z, 18 * z);
        g.setStroke(new BasicStroke(1.4f * z)); int x = im.getWidth() - 20 * z, y = 9 * z, d = 9 * z;
        g.drawLine(x, y, x + d, y + d); g.drawLine(x + d, y, x, y + d); g.drawRect(x - 22 * z, y, d, d); g.drawLine(x - 44 * z, y + d, x - 35 * z, y + d);
    }
}
