# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-tv-provider-parliaments/main/icon.png' card_color='#0D3B66' width='50' height='50' style='vertical-align:bottom'/> Parliaments' television

17 channels from twelve countries' parliaments, live: Denmark, Ireland, the Netherlands, Italy, Spain, Portugal, Estonia, New Zealand, Brazil, Chile, Mexico and Ecuador. Your own country's comes first. Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS with a screen that shows web pages.

"Play …" works with [ovos-media-provider-tv](https://github.com/emkay-voice/ovos-media-provider-tv) alone.
[ovos-skill-tv](https://github.com/emkay-voice/ovos-skill-tv) adds the rest of a television: "show …", "next channel", what is on, and other rooms.

This is an alpha. It is not made or approved by any parliament.

## Examples

- "Play Oireachtas TV", "play the Irish parliament"
- "Spil Irlands parlament", "vis Folketinget"
- "What is on Oireachtas TV?"

## You turn it on yourself

Install it, and then turn it on in the control panel under *Television → Providers*. It is off until you do, because there are terms to
read first.

Most parliaments say themselves on what conditions their pictures may be used. This is what we read, 28 December 2026:

| Channel | In short | Its own words |
|---|---|---|
| Folketinget, Denmark | its television may be used, unchanged and not built upon. For sharing it offers a code for its own player; that is for one meeting at a time, so this plays the channel's own stream instead, which the terms we have seen don't mention | [Tv fra Folketinget](https://www.ft.dk/da/aktuelt/tv-fra-folketinget/tv_kanalen_folketinget) |
| Oireachtas TV, Dáil Éireann and Seanad Éireann, Ireland | a licence of its own, embedding included: name the source and the licence; not for advertising, satire or light entertainment. It doesn't mention the live channel by name | [Licence](https://www.oireachtas.ie/en/open-data/license-2/) |
| Tweede Kamer, the Netherlands (the chamber and the events channel) | free for media and others, for journalism, free expression, teaching and research; the source named; not for advertising or entertainment, and not kept | [Licentievoorwaarden (PDF)](https://www.tweedekamer.nl/sites/default/files/atoms/files/licentievoorwaarden_audiovisueel_materiaal_tweede_kamer.pdf) |
| Senato TV, Italy | Creative Commons BY, unchanged, the source named | [Avviso legale](https://www.senato.it/guida-al-sito/avviso-legale) |
| Canal Parlamento, Spain | what is on the site may be re-used, unchanged and with the source named. It doesn't mention video | [Aviso legal](https://www.congreso.es/en/cem/aviso-legal) |
| Parliament TV, New Zealand | available on the conditions in the Standing Orders; not for commercial advertising or sponsorship | [Appendix D](https://www.parliament.nz/en/pb/parliamentary-rules/standing-orders-2020-by-chapter/appendix-d-coverage-of-proceedings) |
| TV Câmara, Brazil | the live legislative broadcasts are Creative Commons BY 4.0; the rest whole and unchanged, its mark kept | [Termos de uso](https://www.camara.leg.br/tv/termos-de-uso/) |
| TV Senado, Chile | reproduction is allowed, unaltered; not for mockery, propaganda or advertising | [Uso de los registros](https://tv.senado.cl/tvsenado/uso-de-los-registros-audiovisuales-de-las-sesiones/2019-04-23/145409.html) |
| Canal del Congreso, Mexico (three channels) | its signal and programmes are public, and any medium may use them, naming the source and keeping its mark; what others have made is left out of that | [Reglamento, art. 6 (PDF)](https://tabasco.gob.mx/leyes/federales/reglamento/pdf/1446) |
| Riigikogu, Estonia | its videos are Creative Commons BY-SA. It doesn't mention the live picture by name | [Videos](https://www.riigikogu.ee/en/news-and-publications/multimedia/videos/) |
| ARTV, Portugal | **we found no conditions**, neither yes nor no. This is the stream its own page plays | [Canal Parlamento](https://canal.parlamento.pt) |
| TV Legislativa, Ecuador | **we found no conditions**, neither yes nor no; its page says all rights reserved. This is the stream its own page plays | [TV Legislativa](https://tvl.asambleanacional.gob.ec) |

A parliament that says no isn't here, and neither is a stream from an address that isn't its own page's. Germany's and Norway's give their live
picture to those who ask or have an agreement. The Czech, Bulgarian and Hungarian parliaments allow it, but send only during their meetings;
they come when the television can say so instead of showing a black picture.
The European Parliament and the United Nations are in
[ovos-tv-provider-public](https://github.com/emkay-voice/ovos-tv-provider-public).

This provider plays the stream from the sender's own server, unchanged and with the sender's name. It records nothing and passes nothing on.
Whether that is all right for you is yours to judge. We are not lawyers, and this is our reading, not legal advice. Do you send one of
these, and want it otherwise? [Say so](https://github.com/emkay-voice/ovos-tv-provider-parliaments/issues).

## What is on

The television's own guide has something for Denmark (with ovos-skill-tv 0.1.0a19 or newer), Ireland, Italy, Portugal and New Zealand. For the others it can't say what is on. Between the
meetings some send other programmes, and some, like the Dutch and the Irish chambers, only a sign that says there is no meeting.

## Without the control panel

This provider is turned on in the television's settings, `~/.config/mycroft/media_providers/tv.json`, by its name `parliaments` in `accepted`.
It has no other settings.

First read [You turn it on yourself](#you-turn-it-on-yourself) above, and the terms it links to. Turning it on means you have read and
accept them:

```json
{
  "accepted": ["parliaments"]
}
```

Make the file if it isn't there. If it is, add your line inside its `{ }` and keep the rest. If there already is an `accepted`, add the
name to its list. Restart OpenVoiceOS afterwards. Take the name out of the list to turn it off again.

## On another screen in the house

The channels are ordinary streams, so they can go to a television too: a Chromecast, a Kodi, or a screen Home Assistant knows. "Show Oireachtas TV in the kitchen"
finds the screen in that room. It takes an Emkay Home, or
[ovos-PHAL-plugin-media-output](https://github.com/emkay-voice/ovos-PHAL-plugin-media-output) on the device: see
[On another screen in the house](https://github.com/emkay-voice/ovos-skill-tv#on-another-screen-in-the-house). It is not yet tried with
these channels on a real television.

## Languages

The terms, and names like "the Irish parliament", are in Emkay's 14 languages. The parliaments speak their own. Everything except English and Danish is machine translated.

## Tags

#television #parliament #politics #democracy #emkay

## Questions and ideas

Ask or share an idea in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-tv-provider-parliaments/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen. That is the provider; the channels and what they send are the parliaments' own.
