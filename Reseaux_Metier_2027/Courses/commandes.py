"""Ce que fait chaque commande : (motif, (fr, en, ar)). La première règle qui correspond gagne.
Utilisé sous chaque bloc de code du cours et des TP."""
import re

C = [
(r"^enable$", ("passer en mode administrateur", "go to administrator mode", "الدخول إلى وضع المسير")),
(r"^configure terminal$|^conf t$", ("entrer dans les réglages", "enter the settings", "الدخول إلى الإعدادات")),
(r"^end$", ("sortir de tous les réglages", "leave all the settings", "الخروج من كل الإعدادات")),
(r"^exit$", ("reculer d'un niveau", "go back one level", "الرجوع مستوى واحدًا")),
(r"^hostname (\S+)", ("l'appareil s'appelle {0}", "the device is called {0}", "اسم الجهاز هو {0}")),
(r"^interface \S+\.\d+$", ("créer le sous-port du VLAN", "create the sub-port of the VLAN", "إنشاء المنفذ الفرعي للشبكة")),
(r"^interface range", ("choisir plusieurs ports à la fois", "choose several ports at once", "اختيار عدة منافذ معًا")),
(r"^interface vlan ?(\d+)", ("entrer dans la porte du VLAN {0} (SVI)", "enter the door of VLAN {0} (SVI)", "الدخول إلى باب VLAN {0} (SVI)")),
(r"^interface port-channel", ("choisir le lien EtherChannel", "choose the EtherChannel link", "اختيار رابط EtherChannel")),
(r"^interface (\S+)", ("entrer dans le port {0}", "enter port {0}", "الدخول إلى المنفذ {0}")),
(r"^encapsulation dot1Q", ("lire l'étiquette de ce VLAN", "read the label of this VLAN", "قراءة بطاقة هذه الشبكة")),
(r"^ipconfig", ("voir mes adresses (Windows)", "see my addresses (Windows)", "عرض عناويني (Windows)")),
(r"^telnet", ("entrer à distance, en clair", "log in from far, in clear text", "الدخول من بعيد دون تشفير")),
(r"^ip address", ("donner une adresse et un masque", "give an address and a mask", "إعطاء عنوان وقناع")),
(r"^no shutdown", ("allumer le port", "turn the port on", "تشغيل المنفذ")),
(r"^shutdown", ("éteindre le port", "turn the port off", "إيقاف المنفذ")),
(r"^ipv6 unicast-routing", ("allumer le routage IPv6", "turn on IPv6 routing", "تشغيل توجيه IPv6")),
(r"^ipv6 address", ("donner une adresse IPv6", "give an IPv6 address", "إعطاء عنوان IPv6")),
(r"^ipv6 route", ("écrire une route IPv6 à la main", "type an IPv6 route by hand", "كتابة طريق IPv6 باليد")),
(r"^ipv6 ospf", ("mettre OSPF pour IPv6 sur ce port", "put OSPF for IPv6 on this port", "تشغيل OSPF مع IPv6 على هذا المنفذ")),
(r"^vlan (\d+)", ("créer le VLAN {0}", "create VLAN {0}", "إنشاء VLAN {0}")),
(r"^name ", ("donner un nom au VLAN", "give the VLAN a name", "إعطاء اسم للشبكة VLAN")),
(r"^switchport mode access", ("port pour un seul VLAN", "port for one VLAN only", "منفذ لشبكة VLAN واحدة")),
(r"^switchport mode trunk", ("port pour plusieurs VLAN", "port for many VLANs", "منفذ لعدة شبكات VLAN")),
(r"^switchport access vlan (\d+)", ("mettre le port dans le VLAN {0}", "put the port in VLAN {0}", "وضع المنفذ في VLAN {0}")),
(r"^switchport trunk allowed vlan remove", ("enlever un VLAN de la liste", "remove one VLAN from the list", "حذف VLAN من القائمة")),
(r"^switchport trunk allowed vlan add", ("ajouter un VLAN à la liste", "add one VLAN to the list", "إضافة VLAN إلى القائمة")),
(r"^switchport trunk allowed", ("dire quels VLAN passent", "say which VLANs may pass", "تحديد شبكات VLAN المسموحة")),
(r"^switchport port-security maximum", ("nombre de cartes réseau permises", "number of network cards allowed", "عدد بطاقات الشبكة المسموحة")),
(r"^switchport port-security mac-address sticky", ("retenir les cartes déjà vues", "remember the cards already seen", "حفظ البطاقات التي رآها")),
(r"^switchport port-security", ("allumer la sécurité du port", "turn on port security", "تشغيل أمن المنفذ")),
(r"^spanning-tree mode", ("choisir le STP rapide", "choose the fast STP", "اختيار STP السريع")),
(r"^spanning-tree vlan", ("faire de ce switch le chef", "make this switch the leader", "جعل هذا المبدّل رئيسًا")),
(r"^channel-group", ("coller les câbles en un seul lien", "join the cables into one link", "جمع الكوابل في رابط واحد")),
(r"^lldp run", ("se présenter aux voisins", "say hello to the neighbours", "التعريف بالنفس للجيران")),
(r"^ip routing", ("allumer le routage sur le switch", "turn on routing on the switch", "تشغيل التوجيه في المبدّل")),
(r"^ip route 0\.0\.0\.0", ("tout le reste part par ici", "everything else goes this way", "كل الباقي يمر من هنا")),
(r"^ip route .* 200$", ("route de secours (distance 200)", "spare route (distance 200)", "طريق احتياطي (المسافة 200)")),
(r"^no ip route", ("effacer la route", "delete the route", "حذف الطريق")),
(r"^ip route", ("réseau, masque, prochain routeur", "network, mask, next router", "الشبكة، القناع، الموجّه التالي")),
(r"^router ospf", ("allumer OSPF", "turn on OSPF", "تشغيل OSPF")),
(r"^router-id", ("donner un nom au routeur dans OSPF", "name the router inside OSPF", "تسمية الموجّه في OSPF")),
(r"^passive-interface", ("ne pas chercher de voisin ici", "look for no neighbour here", "لا نبحث عن جار هنا")),
(r"^ip ospf \d+ area", ("mettre ce port dans OSPF, zone 0", "put this port in OSPF, area 0", "إدخال المنفذ في OSPF، المنطقة 0")),
(r"^ip ospf network", ("lien direct entre deux routeurs", "direct link between two routers", "رابط مباشر بين موجّهين")),
(r"^network .* area", ("annoncer ce réseau dans OSPF", "announce this network in OSPF", "إعلان هذه الشبكة في OSPF")),
(r"^ip dhcp excluded", ("adresses à ne pas distribuer", "addresses we do not give out", "عناوين لا نوزّعها")),
(r"^ip dhcp pool", ("créer une réserve d'adresses", "create a pool of addresses", "إنشاء مجموعة عناوين")),
(r"^network ", ("le réseau à distribuer", "the network to give out", "الشبكة التي نوزّعها")),
(r"^default-router", ("la passerelle donnée aux PC", "the gateway given to the PCs", "البوابة التي تأخذها الحواسيب")),
(r"^dns-server", ("le DNS donné aux PC", "the DNS given to the PCs", "خادم DNS الذي تأخذه الحواسيب")),
(r"^ip nat inside source", ("traduire la liste 1 avec l'adresse du port", "translate list 1 with the port address", "ترجمة القائمة 1 بعنوان المنفذ")),
(r"^ip nat inside", ("ce côté est chez nous", "this side is ours", "هذه الجهة عندنا")),
(r"^ip nat outside", ("ce côté est Internet", "this side is the Internet", "هذه الجهة هي الإنترنت")),
(r"^access-list", ("dire quelles adresses sont traduites", "say which addresses are translated", "تحديد العناوين التي نترجمها")),
(r"^ip domain", ("nom de domaine, demandé pour la clé", "domain name, needed for the key", "اسم النطاق، لازم للمفتاح")),
(r"^crypto key", ("fabriquer la clé de SSH", "make the SSH key", "صنع مفتاح SSH")),
(r"^ip ssh version", ("utiliser seulement SSH 2", "use only SSH 2", "استعمال النسخة 2 من SSH")),
(r"^username", ("créer un compte", "create an account", "إنشاء حساب")),
(r"^line vty", ("régler l'entrée à distance", "set up remote login", "ضبط الدخول من بعيد")),
(r"^transport input ssh", ("accepter SSH, refuser Telnet", "accept SSH, refuse Telnet", "قبول SSH ورفض Telnet")),
(r"^login local", ("demander un compte de l'appareil", "ask for an account of the device", "طلب حساب من الجهاز")),
(r"^aaa new-model", ("allumer AAA", "turn on AAA", "تشغيل AAA")),
(r"^tacacs server", ("créer la fiche du serveur", "create the server entry", "إنشاء بطاقة الخادم")),
(r"^address ipv4", ("l'adresse du serveur", "the address of the server", "عنوان الخادم")),
(r"^key ", ("le secret partagé avec le serveur", "the secret shared with the server", "السر المشترك مع الخادم")),
(r"^aaa authentication", ("demander au serveur, sinon en local", "ask the server, else local", "نسأل الخادم وإلا محليًّا")),
(r"^ip access-list extended", ("créer une liste d'accès avec un nom", "create a named access list", "إنشاء قائمة وصول باسم")),
(r"^deny", ("refuser ce trafic", "refuse this traffic", "منع هذه الحركة")),
(r"^permit", ("accepter ce trafic", "accept this traffic", "السماح بهذه الحركة")),
(r"^ip access-group", ("poser la liste sur le port, à l'entrée", "put the list on the port, going in", "وضع القائمة على المنفذ عند الدخول")),
(r"^ip dhcp snooping trust", ("ici se trouve le vrai serveur", "the real server is here", "هنا يوجد الخادم الحقيقي")),
(r"^ip dhcp snooping vlan", ("surveiller DHCP dans ces VLAN", "watch DHCP in these VLANs", "مراقبة DHCP في هذه الشبكات")),
(r"^ip dhcp snooping", ("allumer DHCP snooping", "turn on DHCP snooping", "تشغيل DHCP snooping")),
(r"^ip arp inspection trust", ("ne pas contrôler ce port", "do not check this port", "لا نراقب هذا المنفذ")),
(r"^ip arp inspection", ("contrôler les messages ARP", "check the ARP messages", "مراقبة رسائل ARP")),
(r"^storm-control", ("limiter les messages à tous", "limit messages sent to all", "تحديد الرسائل الموجهة للجميع")),
(r"^show interfaces status", ("état de chaque port", "state of each port", "حالة كل منفذ")),
(r"^show interfaces trunk", ("les trunks et leurs VLAN", "the trunks and their VLANs", "روابط trunk وشبكاتها")),
(r"^show ip interface brief", ("adresses et état des ports", "addresses and state of the ports", "عناوين المنافذ وحالتها")),
(r"^show ipv6 interface brief", ("adresses IPv6 des ports", "IPv6 addresses of the ports", "عناوين IPv6 للمنافذ")),
(r"^show mac address-table", ("qui est derrière quel port", "who is behind which port", "من يوجد خلف كل منفذ")),
(r"^show vlan brief", ("les VLAN et leurs ports", "the VLANs and their ports", "شبكات VLAN ومنافذها")),
(r"^show spanning-tree", ("qui est le chef, quel port est bloqué", "who leads, which port is blocked", "من الرئيس وأي منفذ مغلق")),
(r"^show etherchannel", ("état des liens collés", "state of the joined links", "حالة الروابط المجموعة")),
(r"^show lldp", ("la liste des voisins", "the list of neighbours", "قائمة الجيران")),
(r"^show ip route", ("la table de routage", "the routing table", "جدول التوجيه")),
(r"^show ip ospf neighbor", ("les voisins OSPF", "the OSPF neighbours", "جيران OSPF")),
(r"^show standby", ("qui est actif, qui attend", "who is active, who waits", "من يعمل ومن ينتظر")),
(r"^show ip dhcp binding", ("les adresses déjà données", "the addresses already given", "العناوين التي وُزّعت")),
(r"^show ip nat", ("les traductions en cours", "the current translations", "الترجمات الحالية")),
(r"^show access-lists", ("les lignes et leur compteur", "the lines and their counter", "الأسطر وعدّادها")),
(r"^show port-security", ("les ports protégés", "the protected ports", "المنافذ المحمية")),
(r"^show ip ssh", ("l'état de SSH", "the state of SSH", "حالة SSH")),
(r"^show logging", ("le journal de l'appareil", "the log of the device", "سجل الجهاز")),
(r"^show running-config", ("tous les réglages actuels", "all the current settings", "كل الإعدادات الحالية")),
(r"^copy running-config startup-config", ("sauvegarder pour le redémarrage", "save for the next restart", "الحفظ لإعادة التشغيل")),
# Linux
(r"^ping", ("demander « tu es là ? »", "ask “are you there?”", "السؤال «هل أنت هنا؟»")),
(r"^dig .* MX", ("chercher le serveur de courrier", "find the mail server", "البحث عن خادم البريد")),
(r"^dig", ("demander une adresse au DNS", "ask DNS for an address", "طلب عنوان من DNS")),
(r"^ip addr", ("voir mes adresses", "see my addresses", "عرض عناويني")),
(r"^ip route", ("voir ma passerelle", "see my gateway", "عرض بوابتي")),
(r"^ip link", ("voir l'état des cartes réseau", "see the state of the network cards", "حالة بطاقات الشبكة")),
(r"^cat /etc/resolv|^resolvectl", ("voir mon serveur DNS", "see my DNS server", "عرض خادم DNS")),
(r"^nmcli", ("voir les réseaux Wi-Fi", "see the Wi-Fi networks", "عرض شبكات الواي فاي")),
(r"^sudo apt update", ("mettre à jour la liste des programmes", "update the list of programs", "تحديث قائمة البرامج")),
(r"^sudo apt install", ("installer le programme", "install the program", "تثبيت البرنامج")),
(r"^(sudo )?systemctl status", ("voir l'état du service", "see the state of the service", "عرض حالة الخدمة")),
(r"^sudo systemctl restart", ("relancer le service", "restart the service", "إعادة تشغيل الخدمة")),
(r"^sudo systemctl stop", ("arrêter le service", "stop the service", "إيقاف الخدمة")),
(r"^sudo systemctl start", ("démarrer le service", "start the service", "تشغيل الخدمة")),
(r"^sudo nginx -t", ("vérifier les réglages de nginx", "check the nginx settings", "فحص إعدادات nginx")),
(r"^(sudo )?journalctl", ("lire le journal du service", "read the log of the service", "قراءة سجل الخدمة")),
(r"^(sudo )?ss ", ("voir les ports qui écoutent", "see the listening ports", "عرض المنافذ التي تستمع")),
(r"^df", ("voir la place sur le disque", "see the disk space", "عرض مساحة القرص")),
(r"^docker run", ("créer et démarrer le conteneur", "create and start the container", "إنشاء الحاوية وتشغيلها")),
(r"^docker ps", ("voir les conteneurs allumés", "see the running containers", "عرض الحاويات المشغّلة")),
(r"^docker logs", ("lire le journal du conteneur", "read the log of the container", "قراءة سجل الحاوية")),
(r"^docker stop", ("arrêter le conteneur", "stop the container", "إيقاف الحاوية")),
(r"^curl", ("demander la page sans navigateur", "ask for the page with no browser", "طلب الصفحة دون متصفح")),
(r"^echo", ("écrire ce texte dans la page", "write this text in the page", "كتابة هذا النص في الصفحة")),
(r"^tar -c|^(sudo )?tar c", ("faire la copie dans un seul fichier", "make the copy in one file", "صنع النسخة في ملف واحد")),
(r"^(sudo )?tar t", ("voir ce qu'il y a dans la copie", "see what is in the copy", "عرض محتوى النسخة")),
(r"^(sudo )?tar x", ("remettre les fichiers", "restore the files", "استرجاع الملفات")),
(r"^sudo rm", ("effacer la page (exprès !)", "delete the page (on purpose!)", "حذف الصفحة (عمدًا!)")),
(r"^python3", ("lancer le programme", "run the program", "تشغيل البرنامج")),
(r"^ssh ", ("entrer à distance", "log in from far away", "الدخول من بعيد")),
# PowerShell
(r"^New-ADUser", ("créer le compte de Bilal", "create Bilal's account", "إنشاء حساب بلال")),
(r"^Get-ADUser", ("vérifier le compte", "check the account", "التحقق من الحساب")),
(r"^gpupdate", ("appliquer les règles maintenant", "apply the rules now", "تطبيق القواعد الآن")),
]
# installation
C = [
(r"^sudo apt install \./", ("installer le fichier téléchargé", "install the downloaded file", "تثبيت الملف الذي نزّلناه")),
(r"^sudo apt install iputils-ping", ("installer ping", "install ping", "تثبيت ping")),
(r"^sudo apt install (?!nginx curl)(\S+)$", ("installer {0}", "install {0}", "تثبيت {0}")),
(r"^sudo apt install (.+)", ("installer ces programmes", "install these programs", "تثبيت هذه البرامج")),
(r"^sudo usermod -aG (\S+)", ("donner à mon compte le droit {0}", "give my account the {0} right", "إعطاء حسابي صلاحية {0}")),
(r"^cd \S*xdg-user-dir|^cd \"", ("aller dans les téléchargements", "go to the downloads folder", "الدخول إلى مجلد التنزيلات")),
(r"^cd ", ("entrer dans le dossier", "go into the folder", "الدخول إلى المجلد")),
(r"^ls$", ("voir les fichiers du dossier", "see the files in the folder", "عرض ملفات المجلد")),
(r"^mkdir", ("créer un dossier", "make a folder", "إنشاء مجلد")),
(r"^python3 --version", ("voir la version de Python", "see the Python version", "عرض نسخة Python")),
(r"^nslookup -type=mx", ("chercher le serveur de courrier", "find the mail server", "البحث عن خادم البريد")),
(r"^nslookup", ("demander une adresse au DNS", "ask DNS for an address", "طلب عنوان من DNS")),
(r"^ipconfig /all", ("voir toutes mes adresses", "see all my addresses", "عرض كل عناويني")),
(r"^netsh wlan", ("voir l'état du Wi-Fi", "see the state of the Wi-Fi", "عرض حالة الواي فاي")),
(r"^nmcli device status", ("voir l'état des cartes réseau", "see the state of the network cards", "عرض حالة بطاقات الشبكة")),
(r"^ssh -V", ("voir si SSH est installé", "see if SSH is installed", "التحقق من وجود SSH")),
(r"^tracert|^traceroute", ("voir les routeurs du chemin", "see the routers on the way", "عرض موجّهات الطريق")),
(r"^docker run hello-world", ("démarrer un conteneur de test", "start a test container", "تشغيل حاوية للاختبار")),
(r"^wsl --install", ("installer Linux dans Windows", "install Linux inside Windows", "تثبيت Linux داخل Windows")),
(r"^pipx ensurepath", ("le terminal trouvera les programmes", "the terminal will find the programs", "لتجد الطرفية البرامج")),
(r"^pipx install", ("installer Ansible complet", "install the full Ansible", "تثبيت Ansible كاملًا")),
(r"^pipx inject", ("ajouter l'outil qui parle en SSH", "add the tool that speaks SSH", "إضافة أداة الاتصال بـ SSH")),
(r"^ansible --version", ("voir si Ansible marche", "see if Ansible works", "التحقق من عمل Ansible")),
(r"^ansible-galaxy", ("ajouter les commandes Cisco", "add the Cisco commands", "إضافة أوامر Cisco")),
(r"^ansible-playbook", ("lancer la recette sur les switchs", "run the recipe on the switches", "تشغيل الوصفة على المبدّلات")),
(r"^Install-WindowsFeature", ("installer Active Directory et ses outils", "install Active Directory and its tools", "تثبيت الخدمة وأدواتها")),
(r"^Install-ADDSForest", ("créer le domaine ecole.local", "create the domain ecole.local", "إنشاء النطاق ecole.local")),
(r"^New-ADOrganizationalUnit", ("créer le tiroir des professeurs", "create the drawer for teachers", "إنشاء درج الأساتذة")),
(r"^Get-ADDomain", ("vérifier le domaine", "check the domain", "التحقق من النطاق")),
] + C
# lignes de programmes et de fichiers : utilisées pour les commentaires seulement
P = [
(r"^import ipaddress", ("prendre la boîte à outils des adresses", "take the address toolbox", "جلب أدوات العناوين")),
(r"^pc = ", ("l'adresse du PC, avec son masque", "the PC address, with its mask", "عنوان الحاسوب مع القناع")),
(r"^net = pc\.network", ("trouver le réseau du PC", "find the network of the PC", "إيجاد شبكة الحاسوب")),
(r"^net = ", ("le réseau à couper", "the network to cut", "الشبكة التي نقسمها")),
(r"^print\(net\)", ("afficher le réseau", "show the network", "عرض الشبكة")),
(r"^print\(net\.broadcast", ("afficher la dernière adresse", "show the last address", "عرض آخر عنوان")),
(r"^print\(net\.num", ("afficher le nombre de machines", "show the number of hosts", "عرض عدد الأجهزة")),
(r"^for part in", ("pour chaque morceau de taille /26 :", "for each piece of size /26:", "لكل جزء بحجم /26:")),
(r"^print\(part\)", ("afficher ce morceau", "show this piece", "عرض هذا الجزء")),
(r"^print\(\"OK\"\)", ("afficher le mot OK", "show the word OK", "عرض الكلمة OK")),
(r"^vlans = ", ("la liste : numéro, puis nom", "the list: number, then name", "القائمة: الرقم ثم الاسم")),
(r"^\d+: \"\w+\"(, |,|\})", ("la suite de la liste", "the rest of the list", "بقية القائمة")),
(r"^for number, name", ("pour chaque VLAN de la liste :", "for each VLAN in the list:", "لكل VLAN في القائمة:")),
(r"^print\(f\"vlan", ("écrire la ligne « vlan »", "write the “vlan” line", "كتابة سطر vlan")),
(r"^print\(f\" name", ("écrire la ligne « name »", "write the “name” line", "كتابة سطر name")),
(r"^text = ", ("le texte copié du switch", "the text copied from the switch", "النص المنسوخ من المبدّل")),
(r"^Gi1/0/\d (up|down)", ("un port : nom, état, protocole", "one port: name, state, protocol", "منفذ: الاسم والحالة والبروتوكول")),
(r"^for line in", ("pour chaque ligne du texte :", "for each line of the text:", "لكل سطر في النص:")),
(r"^port, status", ("couper la ligne en trois mots", "cut the line into three words", "تقسيم السطر إلى ثلاث كلمات")),
(r"^if status", ("si le port est en panne :", "if the port is down:", "إذا كان المنفذ معطّلًا:")),
(r"^print\(\"CHECK", ("afficher le nom du port", "show the name of the port", "عرض اسم المنفذ")),
(r"^for i in range", ("pour i de 1 à 8 :", "for i from 1 to 8:", "من أجل i من 1 إلى 8:")),
(r"^print\(f\"interface", ("écrire le nom du port", "write the name of the port", "كتابة اسم المنفذ")),
(r"^print\(\" switchport", ("écrire la ligne du VLAN", "write the VLAN line", "كتابة سطر VLAN")),
(r"^\[switches\]", ("le nom du groupe", "the name of the group", "اسم المجموعة")),
(r"^sw\d ansible_host", ("un switch et son adresse", "one switch and its address", "مبدّل وعنوانه")),
(r"^\[switches:vars\]", ("les réglages du groupe", "the settings of the group", "إعدادات المجموعة")),
(r"^ansible_network_os", ("ce sont des appareils Cisco IOS", "these are Cisco IOS devices", "هي أجهزة Cisco IOS")),
(r"^ansible_connection", ("parler en SSH, comme une personne", "talk with SSH, like a person", "الاتصال بـ SSH مثل شخص")),
(r"^ansible switches", ("parler au groupe, demander le mot de passe", "talk to the group, ask for the password", "مخاطبة المجموعة وطلب كلمة السر")),
(r"^-m cisco", ("la commande à envoyer", "the command to send", "الأمر الذي نرسله")),
(r"^- name: VLANs", ("le nom de la recette", "the name of the recipe", "اسم الوصفة")),
(r"^hosts:", ("sur quel groupe ?", "on which group?", "على أي مجموعة؟")),
(r"^gather_facts", ("ne pas chercher d'autres informations", "do not collect other information", "لا نجمع معلومات أخرى")),
(r"^tasks:", ("la liste des travaux", "the list of tasks", "قائمة الأعمال")),
(r"^- name: Create", ("le nom du travail", "the name of the task", "اسم العمل")),
(r"^cisco\.ios\.ios_vlans", ("l'outil qui règle les VLAN", "the tool that sets VLANs", "الأداة التي تضبط VLAN")),
(r"^state: merged", ("ajouter, sans effacer le reste", "add, without deleting the rest", "إضافة دون حذف الباقي")),
(r"^config:", ("les VLAN voulus", "the VLANs we want", "شبكات VLAN المطلوبة")),
(r"^- vlan_id", ("le numéro du VLAN", "the VLAN number", "رقم VLAN")),
(r"^name: ", ("le nom du VLAN", "the VLAN name", "اسم VLAN")),
(r"^-Path", ("dans le tiroir des professeurs", "in the drawer for teachers", "في درج الأساتذة")),
(r"^-AccountPassword", ("demander un mot de passe provisoire", "ask for a temporary password", "طلب كلمة سر مؤقتة")),
(r"^-ChangePassword", ("à changer au début ; compte actif", "to change at first login; account on", "تُغيَّر عند أول دخول؛ الحساب مفعّل")),
]
P = [(re.compile(p), t) for p, t in P]
TITRES = {"route to Oran": ("la route vers Oran", "the route to Oran", "الطريق إلى وهران"), "spare route (floating static)": ("la route de secours", "the spare route", "الطريق الاحتياطي"),
          "everything else: Internet": ("tout le reste : Internet", "everything else: Internet", "كل الباقي: الإنترنت"), "the same idea in IPv6": ("la même idée en IPv6", "the same idea in IPv6", "نفس الفكرة مع IPv6"),
          "OSPFv3 for IPv6, same port": ("OSPF pour IPv6, même port", "OSPF for IPv6, same port", "OSPF مع IPv6 على نفس المنفذ"), "file: hosts.ini": ("le fichier hosts.ini", "the file hosts.ini", "الملف hosts.ini"),
          "then, in the terminal:": ("puis, dans le terminal :", "then, in the terminal:", "ثم في الطرفية:"), "Write the VLAN commands instead of typing them": ("écrire les VLAN sans les taper", "write the VLANs without typing", "كتابة شبكات VLAN آليًّا"),
          'Read a "show" result saved in a text file and list the ports that are down': ("trouver les ports en panne", "find the ports that are down", "إيجاد المنافذ المعطّلة")}
C = [(re.compile(p), t) for p, t in C]
PROMPT = re.compile(r"^\S*[#>] ?|^\$ ")


def remplir(p, l, t):
    g = p.search(l).groups()
    return tuple(x.format(*g) for x in t) if g and "{0}" in t[0] else t


def commente(src, badge):
    """[(ligne sans ancien commentaire, commentaire (fr, en, ar) ou None, est-ce un titre ?)] pour CHAQUE ligne."""
    out, manque = [], []
    for l in src.strip("\n").split("\n"):
        nu = l.strip()
        if nu[:1] in "!#" and not nu.startswith("#>") and nu:
            c = nu.lstrip("!# ").strip()
            out.append((None, TITRES[c], True))
            continue
        if badge not in ("Python", "Cisco IOS"):
            l = re.sub(r"\s{2,}# .*$|\s+# apply.*$", "", l)
        cmd = PROMPT.sub("", l.strip()) if re.match(r"^[A-Z]\w*(\([\w-]+\))?[#>]|^\$ ", l.strip()) else l.strip()
        regles = P + C if badge in ("Python", "YAML") or cmd[:1] in "-[" or cmd.startswith(("ansible", "sw1", "sw2")) else C
        if cmd.startswith(("ansible --version", "ansible-")):
            regles = C
        for p, t in regles:
            if p.search(cmd):
                out.append((l, remplir(p, cmd, t), False))
                break
        else:
            raise ValueError(f"ligne sans commentaire : {l!r}")
    return out


def explique(src, vus):
    """[(commande, (fr, en, ar))] : chaque sorte de commande une seule fois par chapitre (vus)."""
    out = []
    for l in src.strip("\n").split("\n"):
        l = PROMPT.sub("", l) if re.match(r"^[A-Z]\w*(\([\w-]+\))?[#>]|^\$ ", l) else l
        l = re.split(r"\s{2,}#|\s#\s", l)[0].strip()
        if not l or l[0] in "#!-":
            continue
        for p, t in C:
            if p.search(l):
                if t[0] not in vus:
                    vus.add(t[0])
                    out.append((l, remplir(p, l, t)))
                break
    return out
