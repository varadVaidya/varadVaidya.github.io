---
title: "{{ replace .File.ContentBaseName "-" " " | title }}"
date: {{ .Date }}
category: "hardware"      # hardware | cad | firmware | agent
status: "bench"           # bench | active | experiment | archived
stack: []
specs: ""
media:
  poster: ""
repo: ""
description: ""
draft: true
---

## Overview

...

{{< callout type="lessons" >}}
Document what broke, key design trade-offs, and lessons learned.
{{< /callout >}}
