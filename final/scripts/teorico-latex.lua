-- Keep Unicode mathematical alphabets and script variables in LaTeX math.
local labels = {
  ["Def."] = true, ["Obs."] = true, ["Teo."] = true, ["Lema"] = true,
  ["Lema."] = true, ["Prop."] = true, ["Alg."] = true, ["Cor."] = true,
  ["Ej."] = true, ["Sup."] = true, ["Prueba:"] = true, ["Problema:"] = true,
}

function Inlines(inlines)
  local out = pandoc.List()
  local i = 1
  while i <= #inlines do
    local label = inlines[i]
    if label and label.t == "Str" and label.text == "Def."
      and inlines[i + 1] and inlines[i + 1].t == "Space"
      and inlines[i + 2] and inlines[i + 2].t == "Str"
      and inlines[i + 2].text == "cmp." then
      out:insert(pandoc.Strong({label, inlines[i + 1], inlines[i + 2]}))
      i = i + 3
    elseif label and label.t == "Str" and label.text == "Problema"
      and inlines[i + 1] and inlines[i + 1].t == "Space"
      and inlines[i + 2] and inlines[i + 2].t == "Str"
      and inlines[i + 2].text == "(Matrimonio"
      and inlines[i + 3] and inlines[i + 3].t == "Space"
      and inlines[i + 4] and inlines[i + 4].t == "Str"
      and inlines[i + 4].text == "3D):" then
      out:insert(pandoc.Strong({label, inlines[i + 1], inlines[i + 2], inlines[i + 3], inlines[i + 4]}))
      i = i + 5
    else
      if label and label.t == "Str" and (label.text == "Prueba:" or label.text == "Problema:") then
        out:insert(pandoc.Strong({label}))
        i = i + 1
      else
        local number_index = i + 2
        if labels[pandoc.utils.stringify(label)]
          and inlines[i + 1] and inlines[i + 1].t == "Space"
          and inlines[number_index] and inlines[number_index].t == "Str"
          and inlines[number_index].text:match("^%d+[.)]?$") then
          out:insert(pandoc.Strong({label, inlines[i + 1], inlines[number_index]}))
          i = number_index + 1
        elseif label and label.t == "Str" and label.text == "Def." then
          out:insert(pandoc.Strong({label}))
          i = i + 1
        else
          out:insert(label)
          i = i + 1
        end
      end
    end
  end
  return out
end

local function fix_code(text)
  return text:gsub("𝐴", "A"):gsub("𝑅", "R"):gsub("𝐼", "I")
    :gsub("𝓈", "s_src"):gsub("𝓉", "t_sink")
end

function Code(el)
  el.text = fix_code(el.text)
  return el
end

function CodeBlock(el)
  el.text = fix_code(el.text)
  return el
end

function Str(el)
  local text, out, segment_start = el.text, {}, 1
  for byte_pos, codepoint in utf8.codes(el.text) do
    if codepoint >= 0x1D400 and codepoint <= 0x1D7FF then
      if byte_pos > segment_start then
        table.insert(out, pandoc.Str(text:sub(segment_start, byte_pos - 1)))
      end
      local tex
      if codepoint >= 0x1D4B6 and codepoint <= 0x1D4CF then
        tex = "\\mathscr{" .. utf8.char(codepoint - 0x1D4B6 + string.byte("a")) .. "}"
      else
        tex = utf8.char(codepoint)
      end
      table.insert(out, pandoc.Math("InlineMath", tex))
      segment_start = byte_pos + #utf8.char(codepoint)
    end
  end
  if #out == 0 then return el end
  if segment_start <= #text then table.insert(out, pandoc.Str(text:sub(segment_start))) end
  return out
end

function Math(el)
  local out = {}
  for _, codepoint in utf8.codes(el.text) do
    if codepoint == 0x0192 then
      table.insert(out, "\\text{ƒ}")
    elseif codepoint >= 0x1D4B6 and codepoint <= 0x1D4CF then
      table.insert(out, "\\mathscr{" .. utf8.char(codepoint - 0x1D4B6 + string.byte("a")) .. "}")
    else
      table.insert(out, utf8.char(codepoint))
    end
  end
  el.text = table.concat(out)
  return el
end
