// The Opus encoder on its own: packets of the promised size, the same bytes for the same sound, no fall on any
// input, an Ogg Opus file whose pages read back. Bit exactness against the reference decoder is checked by
// `examples/opus.rs` + `tools/proba_opus.py` (they need libopus and ffmpeg).

use cyber_media::ogg;
use cyber_media::opus::{self, Encoder};

fn frames(enc: &mut Encoder, pcm: &[f32]) -> Vec<Vec<u8>> {
    let step = opus::FRAME * enc.channels() as usize;
    pcm.chunks(step).map(|c| enc.encode(c)).collect()
}

#[test]
fn packets_have_their_size_and_header() {
    for ch in [1u8, 2] {
        for rate in [0u32, 6_000, 12_000, 24_000, 64_000, 96_000, 160_000, 320_000, 510_000, 2_000_000] {
            let mut enc = Encoder::new(ch, rate).unwrap();
            let pcm: Vec<f32> = (0..opus::FRAME * ch as usize * 6).map(|i| ((i as f32) * 0.05).sin() * 0.5).collect();
            for p in frames(&mut enc, &pcm) {
                assert_eq!(p.len(), enc.packet_size());
                assert_eq!(p[0], if ch == 2 { 0xFC } else { 0xF8 });
            }
        }
    }
    assert!(Encoder::new(0, 64_000).is_none());
    assert!(Encoder::new(3, 64_000).is_none());
}

#[test]
fn same_sound_same_bytes() {
    let pcm: Vec<f32> = (0..opus::FRAME * 2 * 10).map(|i| ((i as f32) * 0.013).sin() * 0.3).collect();
    let a = frames(&mut Encoder::new(2, 128_000).unwrap(), &pcm);
    let b = frames(&mut Encoder::new(2, 128_000).unwrap(), &pcm);
    assert_eq!(a, b);
}

#[test]
fn strange_input_does_not_fall() {
    let mut s = 1u32;
    let mut rnd = move || {
        s = s.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
        s
    };
    let specials = [f32::NAN, f32::INFINITY, f32::NEG_INFINITY, f32::MAX, f32::MIN, 1e-45, -0.0, 3.0, -7.5];
    for ch in [1u8, 2] {
        for rate in [12_000u32, 20_000, 33_000, 64_000, 200_000, 510_000] {
            let mut enc = Encoder::new(ch, rate).unwrap();
            for round in 0..40 {
                let n = opus::FRAME * ch as usize;
                let len = match round % 5 {
                    0 => 0,
                    1 => n / 3,
                    _ => n,
                };
                let pcm: Vec<f32> = (0..len)
                    .map(|_| {
                        let r = rnd();
                        match r % 4 {
                            0 => specials[(r >> 8) as usize % specials.len()],
                            1 => (r >> 9) as f32 / 4_194_304.0 - 1.0,
                            2 => 0.0,
                            _ => if r & 0x100 != 0 { 1.0 } else { -1.0 },
                        }
                    })
                    .collect();
                let p = enc.encode(&pcm);
                assert_eq!(p.len(), enc.packet_size());
            }
        }
    }
}

#[test]
fn ogg_opus_pages_read_back() {
    let pcm: Vec<f32> = (0..opus::FRAME * 120).map(|i| ((i as f32) * 0.02).sin() * 0.4).collect();
    let mut enc = Encoder::new(1, 64_000).unwrap();
    let packets = frames(&mut enc, &pcm);
    let file = opus::ogg_file(1, &packets, 100);
    let got = ogg::stream(&file, |p| p.starts_with(b"OpusHead"), 1 << 20).unwrap();
    assert_eq!(got.len(), packets.len() + 2);
    assert!(got[1].data.starts_with(b"OpusTags"));
    for (a, b) in got[2..].iter().zip(&packets) {
        assert_eq!(&a.data, b);
    }
}
