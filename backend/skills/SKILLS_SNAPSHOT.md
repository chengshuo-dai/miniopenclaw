<skills>
  <summary>Available local skills that the agent can inspect with read_file.</summary>
  <skill name="weather_lookup" path="skills/get_weather/SKILL.md">
    <description>Look up weather for a specified city and summarize it in a concise user-ready response.</description>
  </skill>
  <skill name="kb-retriever" path="skills/rag-skill/SKILL.md">
    <description>Retrieval and Q&A helper for local knowledge directories. Core flow: navigate layered directory indexes, read PDF/Excel reference guides before processing those files, then perform progressive retrieval with grep, Read, pdfplumber, and pandas without loading entire large files.</description>
  </skill>
  <skill name="retry_lesson_capture" path="skills/retry-lesson-capture/SKILL.md">
    <description>Use after a task fails first but succeeds after changing tools, APIs, parameters, or workflow. Capture reusable lessons in the active SKILL.md and in memory_module_v1/long_term_memory/MEMORY.md.</description>
  </skill>
  <skill name="web_search" path="skills/web-search/SKILL.md">
    <description>Use Tavily to search current information, official documentation, news, market data, and external facts. Use when the user explicitly asks to search, browse, check official sites, provide links, verify facts, or when the task depends on current external information. Prefer the Tavily script in this skill directory instead of scraping search result pages.</description>
  </skill>
</skills>
