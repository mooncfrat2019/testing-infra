import testinfra

def test_os_release(host):
    os_release = host.file("/etc/os-release").content_string
    assert "Alpine Linux" in os_release

def test_nginx_installed(host):
    nginx = host.package("nginx")
    assert nginx.is_installed

def test_nginx_version(host):
    cmd = host.run("nginx -v")
    assert cmd.rc == 0
    assert "nginx" in cmd.stderr