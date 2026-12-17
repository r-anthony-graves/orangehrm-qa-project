# Set Up OrangeHRM Locally

This guide sets up a private copy of OrangeHRM on Windows, so you can run the whole test suite, including the tests that create and delete data.

**The suite is designed for this setup.** Without it, the tests run against the [public demo](run-options.md#run-against-the-public-demo), where 453 of the 501 results are skipped. That's enough for a quick look, but not for a full run.

## What you'll have

| Part | Version tested | Address |
|---|---|---|
| OrangeHRM | 5.9.1 | `http://localhost:8080` |
| Apache | 2.4.72 (Win64) | port 8080 |
| PHP | 8.3.37 (x64, Thread Safe) | runs inside Apache |
| MariaDB | 11.8.10 | port 3306 |

Everything listens on this computer only. Nothing is installed as a Windows service, so it runs only when you start it.

OrangeHRM 5.9.1 supports PHP 7.4 to 8.5 and MariaDB 5.5 to 12.0.

## 1. Download the parts

| Download | From | Choose |
|---|---|---|
| OrangeHRM | [SourceForge](https://sourceforge.net/projects/orangehrm/files/stable/5.9.1/) | `orangehrm-5.9.1.zip` |
| Apache | [Apache Lounge](https://www.apachelounge.com/download/) | Win64 zip |
| PHP | [PHP for Windows](https://windows.php.net/download/) | x64 **Thread Safe** zip. The Non Thread Safe one doesn't include the Apache module. |
| MariaDB | [MariaDB](https://mariadb.org/download/) | Windows x86_64 zip |

Apache and PHP also need the Microsoft Visual C++ Redistributable (x64), which Apache Lounge links to.

Unzip them into `C:\orangehrm-local` so the folders look like this:

```text
C:\orangehrm-local\
├── apache\Apache24\
├── mariadb\          contains bin\
├── orangehrm\        contains installer\, src\ and web\
└── php\              contains php.exe
```

Run all the commands below in one PowerShell window, starting with this:

```powershell
$Root = "C:\orangehrm-local"
$Url  = $Root -replace '\\', '/'
```

## 2. Configure PHP

```powershell
Copy-Item "$Root\php\php.ini-production" "$Root\php\php.ini"
Add-Content "$Root\php\php.ini" @"

extension_dir="$Url/php/ext"
extension=curl
extension=fileinfo
extension=gd
extension=intl
extension=ldap
extension=mbstring
extension=openssl
extension=pdo_mysql
extension=zip
zend_extension=opcache
date.timezone=UTC
"@
& "$Root\php\php.exe" -m
```

The last command lists the loaded modules. It should include the extensions above and show no warnings.

## 3. Create the database server

Choose a password for the database's `root` user. You'll need it again in step 6.

```powershell
$DbPassword = Read-Host "Choose a database root password" -MaskInput   # needs PowerShell 7.1 or newer
& "$Root\mariadb\bin\mariadb-install-db.exe" "--datadir=$Root\mariadb-data" "--password=$DbPassword"
Add-Content "$Root\mariadb-data\my.ini" @"

[mysqld]
bind-address=127.0.0.1
port=3306
character-set-server=utf8mb4
max_allowed_packet=64M
"@
```

## 4. Configure Apache

```powershell
$Conf = "$Root\apache\Apache24\conf\httpd.conf"
$Text = Get-Content $Conf -Raw
$Text = $Text -replace '(?m)^Define SRVROOT .*$', "Define SRVROOT `"$Url/apache/Apache24`""
$Text = $Text -replace '(?m)^Listen 80\s*$', "Listen 127.0.0.1:8080`nListen [::1]:8080"
$Text = $Text -replace '(?m)^#\s*(LoadModule rewrite_module)', '$1'
Set-Content $Conf ($Text + "`nInclude conf/extra/orangehrm.conf`n")

Set-Content "$Root\apache\Apache24\conf\extra\orangehrm.conf" @"
ServerName localhost:8080
LoadFile "$Url/php/libsasl.dll"
LoadFile "$Url/php/libssh2.dll"
LoadModule php_module "$Url/php/php8apache2_4.dll"
PHPIniDir "$Url/php"
<FilesMatch "\.php$">
    SetHandler application/x-httpd-php
</FilesMatch>

DocumentRoot "$Url/orangehrm"
<Directory "$Url/orangehrm">
    Options -Indexes +FollowSymLinks
    AllowOverride All
    Require all granted
    DirectoryIndex index.php
</Directory>
"@
```

## 5. Start it

```powershell
$env:PATH = "$Root\php;$env:PATH"   # lets Apache find PHP's libraries
& "$Root\apache\Apache24\bin\httpd.exe" -t   # should say "Syntax OK"
Start-Process "$Root\mariadb\bin\mariadbd.exe" "--defaults-file=`"$Root\mariadb-data\my.ini`"" -WindowStyle Hidden
Start-Process "$Root\apache\Apache24\bin\httpd.exe" -WindowStyle Hidden
```

Use the same commands, after setting `$Root`, whenever you want to start it again.

## 6. Run the OrangeHRM installer

Open `http://localhost:8080`. The setup wizard appears the first time:

1. **Welcome:** choose **Fresh Installation**.
2. **Licence:** read it, and accept it if you agree.
3. **Database:** choose **New Database**. Use host `127.0.0.1`, port `3306`, a database name such as `orangehrm`, and the privileged user `root` with your password from step 3.
4. **System check:** every item should pass. If one doesn't, fix it and choose **Re-Check**.
5. **Organization:** enter any name and country.
6. **Admin user:** choose a username and a strong password. The tests will sign in with these. Clear the registration box if you don't want to register with OrangeHRM.
7. **Confirm** and choose **Install**.

## 7. Connect the tests

If you haven't set up the test project yet, run `.\setup-pycharm-project.ps1` from the repository root first.

Create a file named `.env` in the repository root, with the admin user you chose in step 6:

```text
BASE_URL=http://localhost:8080
ORANGEHRM_USERNAME=your-admin-username
ORANGEHRM_PASSWORD=your-admin-password
```

Git ignores `.env`, so your password isn't committed. Delete or rename the file to go back to the public demo.

Then add the test data, which includes the accounts the role tests need:

```powershell
python scripts/seed_local_data.py --dry-run   # checks the connection, changes nothing
python scripts/seed_local_data.py             # adds the data; safe to run again
```

See [local test data](../database/seed-data.md) for what it creates. The script refuses to run against anything other than this computer.

## 8. Run the tests

```powershell
python -m pytest -n 4 --dist loadgroup
```

Expect **496 passed and 5 xfailed** in Chromium. The five expected failures are [known OrangeHRM defects](../knowledge-base/case-studies.md). Tests that change data clean up after themselves.

This takes about eight minutes. To run a smaller part, [run by role](run-options.md#run-by-role).

The `baseurl:` line at the top of the output still shows the public demo, because it's read from `pytest.ini`. The tests use `BASE_URL` from `.env`.

## Stop it

```powershell
$Root = "C:\orangehrm-local"
Get-Process httpd | Where-Object Path -like "$Root\*" | Stop-Process -Force
& "$Root\mariadb\bin\mariadb-admin.exe" --host=127.0.0.1 --port=3306 --user=root -p shutdown
```

The second command asks for the database password, then shuts the database down cleanly. Your data is kept.

## If something goes wrong

| Problem | Likely cause |
|---|---|
| Apache doesn't start | Run `httpd.exe -t` to see the error. If port 8080 is in use, change it in both Apache files and in `.env`. |
| `php8apache2_4.dll` is missing | You have the Non Thread Safe PHP. Download the Thread Safe one. |
| Apache can't load the PHP module | The Visual C++ Redistributable is missing, or `$env:PATH` wasn't set in that window. |
| The database doesn't start | Port 3306 is in use, often by another MySQL or MariaDB. |
| Tests are skipped with "run only against a local OrangeHRM" | `.env` is missing, or `BASE_URL` isn't `http://localhost:8080`. |
| Role tests are skipped with "seed accounts not found" | Run `python scripts/seed_local_data.py`. |
