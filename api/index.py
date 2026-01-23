"""Vercel serverless entrypoint.

Vercel's Python runtime imports this file and looks for a WSGI/ASGI callable
named `app`.

On Vercel, the import path can be rooted at `api/`, so we ensure the project
root is on `sys.path` before importing the Flask app.
"""

from __future__ import annotations

import os
import sys
import traceback


PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
	sys.path.insert(0, PROJECT_ROOT)


try:
	from app import app as flask_app

	app = flask_app
except Exception as e:
	# Don't fail the module import on Vercel.
	# Instead, expose a tiny WSGI app that returns diagnostics in the response.
	# This makes the actual root cause visible in the browser.
	details = {
		"exception": repr(e),
		"project_root": PROJECT_ROOT,
		"cwd": os.getcwd(),
		"sys_path": sys.path,
		"project_root_files": sorted(os.listdir(PROJECT_ROOT)) if os.path.isdir(PROJECT_ROOT) else None,
		"api_dir_files": sorted(os.listdir(os.path.dirname(__file__))),
	}
	error_text = (
		"Failed to import Flask app for Vercel. Details:\n"
		+ "\n".join(f"- {k}: {v}" for k, v in details.items())
		+ "\n\nTraceback:\n"
		+ traceback.format_exc()
	)
	try:
		sys.stderr.write(error_text + "\n")
		sys.stderr.flush()
	except Exception:
		pass

	def app(environ, start_response):
		start_response(
			"500 Internal Server Error",
			[("Content-Type", "text/plain; charset=utf-8")],
		)
		return [error_text.encode("utf-8")]
