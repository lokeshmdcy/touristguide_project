try:
	import pymysql
	pymysql.install_as_MySQLdb()
except ImportError:
	# If PyMySQL isn't installed, avoid failing at import time so we can provide
	# a clearer instruction to developers. The actual database driver will still
	# be required at runtime when Django attempts a DB connection.
	# Keep silent here to not break management commands that don't need DB access,
	# but warn the developer via stderr so it's obvious what's missing.
	import sys
	print(
		"Warning: PyMySQL is not installed. To use MySQL, install it with: pip install PyMySQL",
		file=sys.stderr,
	)
