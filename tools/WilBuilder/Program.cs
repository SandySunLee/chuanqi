using System;
using System.Drawing;
using System.IO;
using System.Linq;
using LibraryEditor;

namespace WilBuilder
{
    /// <summary>
    /// Batch PNG -> Crystal .wil library converter.
    /// Usage: WilBuilder.exe &lt;input-dir&gt; &lt;output.wil&gt; [frame-width] [frame-height]
    ///
    /// Each PNG file in the input directory becomes one frame, sorted by file name.
    /// For animated spritesheets, pass frame width/height to slice a single wide PNG into frames.
    /// </summary>
    internal static class Program
    {
        private static int Main(string[] args)
        {
            if (args.Length < 2)
            {
                Console.WriteLine("Usage: WilBuilder <input-dir> <output.wil> [frame-width] [frame-height]");
                Console.WriteLine("  input-dir   : directory containing .png frames (sorted by name)");
                Console.WriteLine("  output.wil  : target .wil library path");
                Console.WriteLine("  frame-w/h   : optional, slice wide spritesheet into fixed-size frames");
                return 1;
            }

            string inputDir = args[0];
            string outputPath = args[1];
            int frameW = args.Length >= 4 ? int.Parse(args[2]) : 0;
            int frameH = args.Length >= 4 ? int.Parse(args[3]) : 0;

            if (!Directory.Exists(inputDir))
            {
                Console.WriteLine($"[ERROR] Input directory not found: {inputDir}");
                return 1;
            }

            string outputDir = Path.GetDirectoryName(Path.GetFullPath(outputPath));
            if (!string.IsNullOrEmpty(outputDir) && !Directory.Exists(outputDir))
                Directory.CreateDirectory(outputDir);

            var lib = new MLibraryV2(outputPath);
            int count = 0;

            var files = Directory.GetFiles(inputDir, "*.png")
                .OrderBy(f => f, StringComparer.OrdinalIgnoreCase)
                .ToArray();

            if (files.Length == 0)
            {
                Console.WriteLine($"[ERROR] No PNG files in: {inputDir}");
                return 1;
            }

            foreach (var file in files)
            {
                using var bitmap = new Bitmap(file);
                if (frameW > 0 && frameH > 0)
                {
                    int cols = bitmap.Width / frameW;
                    int rows = bitmap.Height / frameH;
                    for (int r = 0; r < rows; r++)
                    for (int c = 0; c < cols; c++)
                    {
                        var frame = bitmap.Clone(new Rectangle(c * frameW, r * frameH, frameW, frameH), bitmap.PixelFormat);
                        lib.AddImage(frame, 0, 0);
                        frame.Dispose();
                        count++;
                    }
                }
                else
                {
                    lib.AddImage(bitmap, 0, 0);
                    count++;
                }
            }

            lib.Save();
            Console.WriteLine($"[OK] Created {outputPath} with {count} frames from {files.Length} PNG file(s).");
            return 0;
        }
    }
}
