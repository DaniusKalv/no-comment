// Copyright (c) Example Authors. All rights reserved.

class Store
{
    const string Path = @"C:\data\//share\";
    const string Quoted = @"say ""hi"" // still a string";
    const string Raw = """
        // not a comment
        """;

    // ReSharper disable once InconsistentNaming
    int _count;
}
